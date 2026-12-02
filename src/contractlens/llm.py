import json
import time
from dataclasses import dataclass, field
from pathlib import Path

import instructor
import litellm
from litellm import completion
from litellm.exceptions import APIConnectionError, RateLimitError, Timeout
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_exponential

from contractlens.config import settings
from contractlens.schema import ContractExtraction

litellm.drop_params = True  # ollama ignores params like response_format edge cases gracefully

_ROOT = Path(__file__).resolve().parents[2]
_LEDGER_PATH = _ROOT / "data" / "results" / "llm_calls.jsonl"
PROMPTS_DIR = _ROOT / "prompts"

# Instructor's max_retries counts re-asks after the first attempt; each re-ask sends
# the validation error back to the model. One correction, then the doc is failed.
MAX_CORRECTIONS = 1


class CostLimitExceeded(RuntimeError):
    pass


@dataclass
class SamplingConfig:
    name: str
    temperature: float
    top_p: float


@dataclass(frozen=True)
class Prompt:
    version: str
    system: str
    user_template: str


@dataclass
class ExtractionResult:
    doc_id: str
    model: str
    prompt_version: str
    config_name: str
    temperature: float
    top_p: float
    parsed: ContractExtraction | None
    status: str  # "ok" | "corrected" (valid after the correction) | "failed"
    error: str | None
    latency_s: float
    prompt_tokens: int
    completion_tokens: int
    cost_usd: float
    n_attempts: int
    raw_text_chars: int = field(default=0)


def load_prompt(version: str) -> Prompt:
    folder = PROMPTS_DIR / version
    if not folder.is_dir():
        available = sorted(p.name for p in PROMPTS_DIR.iterdir() if p.is_dir())
        raise ValueError(f"Unknown prompt version '{version}'. Available: {available}")
    return Prompt(
        version=version,
        system=(folder / "system.txt").read_text(encoding="utf-8").strip(),
        user_template=(folder / "user.txt").read_text(encoding="utf-8").strip(),
    )


def _spent_so_far() -> float:
    if not _LEDGER_PATH.exists():
        return 0.0
    total = 0.0
    with open(_LEDGER_PATH, encoding="utf-8") as fh:
        for line in fh:
            try:
                total += json.loads(line).get("cost_usd", 0.0)
            except json.JSONDecodeError:
                continue
    return total


def _log_call(result: ExtractionResult) -> None:
    _LEDGER_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(_LEDGER_PATH, "a", encoding="utf-8") as fh:
        fh.write(
            json.dumps(
                {
                    "doc_id": result.doc_id,
                    "model": result.model,
                    "prompt_version": result.prompt_version,
                    "config": result.config_name,
                    "temperature": result.temperature,
                    "top_p": result.top_p,
                    "status": result.status,
                    "ok": result.error is None,
                    "latency_s": round(result.latency_s, 3),
                    "prompt_tokens": result.prompt_tokens,
                    "completion_tokens": result.completion_tokens,
                    "cost_usd": result.cost_usd,
                    "n_attempts": result.n_attempts,
                    "error": result.error,
                },
                ensure_ascii=False,
            )
            + "\n"
        )


def _response_cost(response) -> float:
    # OpenRouter responses carry the real billed cost in this hidden field;
    # litellm.completion_cost() has no pricing entry for "openrouter/<model>" and raises.
    hidden_cost = getattr(response, "_hidden_params", {}).get("response_cost")
    if hidden_cost is not None:
        return hidden_cost
    try:
        return litellm.completion_cost(completion_response=response) or 0.0
    except Exception:
        return 0.0


_retryable = retry_if_exception_type((APIConnectionError, RateLimitError, Timeout, TimeoutError))


def _call_once(model: str, text: str, prompt: Prompt, cfg: SamplingConfig, timeout: float, usage: dict):
    # Small local models (served via Ollama) are unreliable at OpenAI-style tool
    # calling; cloud models keep the default TOOLS mode, the most reliable path there.
    is_ollama = model.startswith("ollama/")
    # instructor.Mode.JSON (schema-in-prompt + format=json) made llama3.2:3b
    # frequently echo the JSON *schema* itself instead of filling in values
    # (~70% failure rate in testing). MD_JSON (ask for a fenced ```json block,
    # no schema echoed into the response) was far more reliable for this model.
    mode = instructor.Mode.MD_JSON if is_ollama else instructor.Mode.TOOLS
    client = instructor.from_litellm(completion, mode=mode)

    # Fired once per model response, including the invalid ones that get corrected,
    # so tokens and cost cover every attempt rather than only the last one.
    def on_response(response):
        usage["attempts"] += 1
        u = getattr(response, "usage", None)
        if u:
            usage["prompt_tokens"] += getattr(u, "prompt_tokens", 0) or 0
            usage["completion_tokens"] += getattr(u, "completion_tokens", 0) or 0
        usage["cost_usd"] += _response_cost(response)

    def on_parse_error(_error):
        usage["parse_errors"] += 1

    client.on("completion:response", on_response)
    client.on("parse:error", on_parse_error)

    @retry(
        retry=_retryable,
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=1, max=8),
        reraise=True,
    )
    def _do_call():
        kwargs = dict(
            model=model,
            response_model=ContractExtraction,
            max_retries=MAX_CORRECTIONS,
            timeout=timeout,
            temperature=cfg.temperature,
            top_p=cfg.top_p,
            messages=[
                {"role": "system", "content": prompt.system},
                {"role": "user", "content": prompt.user_template.format(text=text)},
            ],
        )
        if is_ollama:
            kwargs["api_base"] = settings.ollama_api_base
            kwargs["num_ctx"] = 8192
        return client.chat.completions.create(**kwargs)

    return _do_call()


def extract_contract(
    doc_id: str,
    text: str,
    model: str,
    prompt: Prompt,
    cfg: SamplingConfig,
    timeout: float | None = None,
    enforce_cost_limit: bool = True,
) -> ExtractionResult:
    timeout = timeout if timeout is not None else settings.request_timeout_s

    if enforce_cost_limit and _spent_so_far() >= settings.cost_limit_usd:
        raise CostLimitExceeded(
            f"COST_LIMIT_USD={settings.cost_limit_usd} reached; refusing further cloud calls."
        )

    usage = {"attempts": 0, "parse_errors": 0, "prompt_tokens": 0, "completion_tokens": 0, "cost_usd": 0.0}
    start = time.monotonic()
    parsed = None
    error = None
    try:
        parsed = _call_once(model, text, prompt, cfg, timeout, usage)
    except Exception as exc:  # noqa: BLE001 - we want to record *any* failure and keep going
        error = f"{type(exc).__name__}: {exc}"

    if error is not None:
        status = "failed"
    elif usage["parse_errors"] > 0:
        status = "corrected"
    else:
        status = "ok"

    result = ExtractionResult(
        doc_id=doc_id,
        model=model,
        prompt_version=prompt.version,
        config_name=cfg.name,
        temperature=cfg.temperature,
        top_p=cfg.top_p,
        parsed=parsed,
        status=status,
        error=error,
        latency_s=time.monotonic() - start,
        prompt_tokens=usage["prompt_tokens"],
        completion_tokens=usage["completion_tokens"],
        cost_usd=usage["cost_usd"],
        n_attempts=usage["attempts"],
        raw_text_chars=len(text),
    )
    _log_call(result)
    return result
