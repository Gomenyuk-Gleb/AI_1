# Extraction evaluation report

| model                         | config          |   valid % |   field acc |   p50 (s) |   p95 (s) |    $/doc |   $/1000 docs |
|-------------------------------|-----------------|-----------|-------------|-----------|-----------|----------|---------------|
| ollama/llama3.2:3b            | a_deterministic |        60 |       0.335 |     24.77 |     58.89 | 0        |         0     |
| ollama/llama3.2:3b            | b_creative      |        50 |       0.438 |     29.37 |     82.26 | 0        |         0     |
| openrouter/openai/gpt-4o-mini | a_deterministic |       100 |       0.911 |      2.82 |      3.77 | 0.000783 |         0.783 |
| openrouter/openai/gpt-4o-mini | b_creative      |       100 |       0.911 |      2.72 |      3.46 | 0.000444 |         0.444 |

## ollama/llama3.2:3b / a_deterministic

{
  "file": "data/results/local/a_deterministic.jsonl",
  "model": "ollama/llama3.2:3b",
  "config": "a_deterministic",
  "n_total": 10,
  "n_valid": 6,
  "valid_pct": 60.0,
  "n_graded_against_golden": 10,
  "overall_field_accuracy": 0.335,
  "field_accuracy": {
    "agreement_type": 0.4,
    "parties_f1": 0.546,
    "effective_date": 0.3,
    "governing_law": 0.2,
    "term_description": 0.1,
    "has_termination_clause": 0.4,
    "has_confidentiality_clause": 0.4
  },
  "latency_p50_s": 24.77,
  "latency_p95_s": 58.89,
  "avg_cost_usd_per_doc": 0.0,
  "cost_usd_per_1000_docs": 0.0
}

## ollama/llama3.2:3b / b_creative

{
  "file": "data/results/local/b_creative.jsonl",
  "model": "ollama/llama3.2:3b",
  "config": "b_creative",
  "n_total": 10,
  "n_valid": 5,
  "valid_pct": 50.0,
  "n_graded_against_golden": 10,
  "overall_field_accuracy": 0.438,
  "field_accuracy": {
    "agreement_type": 0.3,
    "parties_f1": 0.466,
    "effective_date": 0.4,
    "governing_law": 0.5,
    "term_description": 0.1,
    "has_termination_clause": 0.5,
    "has_confidentiality_clause": 0.8
  },
  "latency_p50_s": 29.37,
  "latency_p95_s": 82.26,
  "avg_cost_usd_per_doc": 0.0,
  "cost_usd_per_1000_docs": 0.0
}

## openrouter/openai/gpt-4o-mini / a_deterministic

{
  "file": "data/results/cloud/a_deterministic.jsonl",
  "model": "openrouter/openai/gpt-4o-mini",
  "config": "a_deterministic",
  "n_total": 10,
  "n_valid": 10,
  "valid_pct": 100.0,
  "n_graded_against_golden": 10,
  "overall_field_accuracy": 0.911,
  "field_accuracy": {
    "agreement_type": 1.0,
    "parties_f1": 0.98,
    "effective_date": 0.8,
    "governing_law": 1.0,
    "term_description": 0.7,
    "has_termination_clause": 0.9,
    "has_confidentiality_clause": 1.0
  },
  "latency_p50_s": 2.82,
  "latency_p95_s": 3.77,
  "avg_cost_usd_per_doc": 0.000783,
  "cost_usd_per_1000_docs": 0.783
}

## openrouter/openai/gpt-4o-mini / b_creative

{
  "file": "data/results/cloud/b_creative.jsonl",
  "model": "openrouter/openai/gpt-4o-mini",
  "config": "b_creative",
  "n_total": 10,
  "n_valid": 10,
  "valid_pct": 100.0,
  "n_graded_against_golden": 10,
  "overall_field_accuracy": 0.911,
  "field_accuracy": {
    "agreement_type": 1.0,
    "parties_f1": 0.98,
    "effective_date": 0.8,
    "governing_law": 1.0,
    "term_description": 0.7,
    "has_termination_clause": 0.9,
    "has_confidentiality_clause": 1.0
  },
  "latency_p50_s": 2.72,
  "latency_p95_s": 3.46,
  "avg_cost_usd_per_doc": 0.000444,
  "cost_usd_per_1000_docs": 0.444
}

