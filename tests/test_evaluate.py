import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "eval"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from evaluate import bool_match, date_match, evaluate_file, parties_f1, text_match  # noqa: E402

GOLD = {
    "agreement_type": "lease",
    "parties": [{"name": "Acme Corp", "role": "first_party"}],
    "effective_date": "2001-01-01",
    "governing_law": None,
    "term_description": None,
    "has_termination_clause": True,
    "has_confidentiality_clause": False,
}


def _record(doc_id, extraction, status):
    return {
        "doc_id": doc_id,
        "model": "m",
        "prompt_version": "v2",
        "config": "a_deterministic",
        "temperature": 0.0,
        "top_p": 1.0,
        "status": status,
        "latency_s": 1.0,
        "cost_usd": 0.0,
        "extraction": extraction,
    }


def test_failed_extraction_stays_in_denominator(tmp_path):
    path = tmp_path / "run.jsonl"
    rows = [_record("d1", GOLD, "corrected"), _record("d2", None, "failed")]
    path.write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")

    summary = evaluate_file(str(path), {"d1": GOLD, "d2": GOLD})

    assert summary["n_graded_against_golden"] == 2
    assert summary["valid_pct"] == 50.0
    assert summary["corrected_pct"] == 50.0
    assert summary["field_accuracy"]["agreement_type"] == 0.5


def test_date_match_both_null():
    assert date_match(None, None) is True


def test_date_match_normalizes_case_and_whitespace():
    assert date_match(" 2001-08-13 ", "2001-08-13") is True


def test_date_match_mismatch():
    assert date_match("2001-08-13", "2001-08-14") is False


def test_bool_match_coerces_truthy():
    assert bool_match(True, True) is True
    assert bool_match(False, True) is False


def test_text_match_fuzzy_ok_for_close_strings():
    assert text_match("Delaware", "State of Delaware") is True


def test_text_match_both_null():
    assert text_match(None, None) is True


def test_parties_f1_perfect_match():
    pred = [{"name": "Acme Corp", "role": "first_party"}]
    gold = [{"name": "Acme Corp", "role": "first_party"}]
    assert parties_f1(pred, gold) == 1.0


def test_parties_f1_partial_match():
    pred = [{"name": "Acme Corp"}, {"name": "Totally Unrelated Inc"}]
    gold = [{"name": "Acme Corporation"}, {"name": "Beta LLC"}]
    f1 = parties_f1(pred, gold)
    assert 0.0 < f1 < 1.0


def test_parties_f1_empty_both():
    assert parties_f1([], []) == 1.0


def test_parties_f1_empty_pred_nonempty_gold():
    assert parties_f1([], [{"name": "Acme"}]) == 0.0
