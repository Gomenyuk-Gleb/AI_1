# Extraction evaluation report

Golden set: 10 documents. A document with invalid JSON after one correction attempt counts as wrong on every field. `fixed by retry %` = share of documents that were invalid on the first attempt and became valid after the correction.

| model                         | prompt   | sampling                           |   valid % |   fixed by retry % |   field acc |   type |   parties F1 |   date |   law |   term |   termination |   confid. |   p50 (s) |   p95 (s) |   $/1000 docs |
|-------------------------------|----------|------------------------------------|-----------|--------------------|-------------|--------|--------------|--------|-------|--------|---------------|-----------|-----------|-----------|---------------|
| ollama/llama3.2:3b            | v1       | a_deterministic (t=0.0, top_p=1.0) |        70 |                 40 |       0.38  |    0.5 |        0.66  |    0.3 |   0.2 |    0.1 |           0.5 |       0.4 |     19.07 |     36.33 |         0     |
| ollama/llama3.2:3b            | v1       | b_creative (t=0.7, top_p=0.9)      |        80 |                 40 |       0.409 |    0.5 |        0.76  |    0.2 |   0.3 |    0.2 |           0.6 |       0.3 |     14.13 |     25.96 |         0     |
| ollama/llama3.2:3b            | v2       | a_deterministic (t=0.0, top_p=1.0) |        40 |                 20 |       0.311 |    0.2 |        0.38  |    0.3 |   0.4 |    0.2 |           0.2 |       0.5 |     21.81 |     47.48 |         0     |
| ollama/llama3.2:3b            | v2       | b_creative (t=0.7, top_p=0.9)      |        30 |                  0 |       0.267 |    0.1 |        0.267 |    0.2 |   0.3 |    0.1 |           0.3 |       0.6 |     16.49 |     54.54 |         0     |
| openrouter/openai/gpt-4o-mini | v1       | a_deterministic (t=0.0, top_p=1.0) |       100 |                  0 |       0.852 |    1   |        0.967 |    0.8 |   0.7 |    0.6 |           0.9 |       1   |      2.81 |      5.62 |         0.762 |
| openrouter/openai/gpt-4o-mini | v1       | b_creative (t=0.7, top_p=0.9)      |       100 |                  0 |       0.871 |    1   |        1     |    0.8 |   0.7 |    0.7 |           0.9 |       1   |      2.85 |      3.49 |         0.429 |
| openrouter/openai/gpt-4o-mini | v2       | a_deterministic (t=0.0, top_p=1.0) |       100 |                  0 |       0.897 |    1   |        0.98  |    0.8 |   1   |    0.6 |           0.9 |       1   |      2.92 |      3.23 |         0.774 |
| openrouter/openai/gpt-4o-mini | v2       | b_creative (t=0.7, top_p=0.9)      |       100 |                  0 |       0.881 |    1   |        0.967 |    0.7 |   1   |    0.6 |           0.9 |       1   |      2.96 |      3.96 |         0.778 |

## ollama/llama3.2:3b / v1 / a_deterministic

{
  "file": "data/results/local/v1/a_deterministic.jsonl",
  "model": "ollama/llama3.2:3b",
  "prompt_version": "v1",
  "config": "a_deterministic",
  "temperature": 0.0,
  "top_p": 1.0,
  "n_total": 10,
  "n_valid": 7,
  "valid_pct": 70.0,
  "n_corrected": 4,
  "corrected_pct": 40.0,
  "n_graded_against_golden": 10,
  "overall_field_accuracy": 0.38,
  "field_accuracy": {
    "agreement_type": 0.5,
    "parties_f1": 0.66,
    "effective_date": 0.3,
    "governing_law": 0.2,
    "term_description": 0.1,
    "has_termination_clause": 0.5,
    "has_confidentiality_clause": 0.4
  },
  "latency_p50_s": 19.07,
  "latency_p95_s": 36.33,
  "avg_cost_usd_per_doc": 0.0,
  "cost_usd_per_1000_docs": 0.0
}

## ollama/llama3.2:3b / v1 / b_creative

{
  "file": "data/results/local/v1/b_creative.jsonl",
  "model": "ollama/llama3.2:3b",
  "prompt_version": "v1",
  "config": "b_creative",
  "temperature": 0.7,
  "top_p": 0.9,
  "n_total": 10,
  "n_valid": 8,
  "valid_pct": 80.0,
  "n_corrected": 4,
  "corrected_pct": 40.0,
  "n_graded_against_golden": 10,
  "overall_field_accuracy": 0.409,
  "field_accuracy": {
    "agreement_type": 0.5,
    "parties_f1": 0.76,
    "effective_date": 0.2,
    "governing_law": 0.3,
    "term_description": 0.2,
    "has_termination_clause": 0.6,
    "has_confidentiality_clause": 0.3
  },
  "latency_p50_s": 14.13,
  "latency_p95_s": 25.96,
  "avg_cost_usd_per_doc": 0.0,
  "cost_usd_per_1000_docs": 0.0
}

## ollama/llama3.2:3b / v2 / a_deterministic

{
  "file": "data/results/local/v2/a_deterministic.jsonl",
  "model": "ollama/llama3.2:3b",
  "prompt_version": "v2",
  "config": "a_deterministic",
  "temperature": 0.0,
  "top_p": 1.0,
  "n_total": 10,
  "n_valid": 4,
  "valid_pct": 40.0,
  "n_corrected": 2,
  "corrected_pct": 20.0,
  "n_graded_against_golden": 10,
  "overall_field_accuracy": 0.311,
  "field_accuracy": {
    "agreement_type": 0.2,
    "parties_f1": 0.38,
    "effective_date": 0.3,
    "governing_law": 0.4,
    "term_description": 0.2,
    "has_termination_clause": 0.2,
    "has_confidentiality_clause": 0.5
  },
  "latency_p50_s": 21.81,
  "latency_p95_s": 47.48,
  "avg_cost_usd_per_doc": 0.0,
  "cost_usd_per_1000_docs": 0.0
}

## ollama/llama3.2:3b / v2 / b_creative

{
  "file": "data/results/local/v2/b_creative.jsonl",
  "model": "ollama/llama3.2:3b",
  "prompt_version": "v2",
  "config": "b_creative",
  "temperature": 0.7,
  "top_p": 0.9,
  "n_total": 10,
  "n_valid": 3,
  "valid_pct": 30.0,
  "n_corrected": 0,
  "corrected_pct": 0.0,
  "n_graded_against_golden": 10,
  "overall_field_accuracy": 0.267,
  "field_accuracy": {
    "agreement_type": 0.1,
    "parties_f1": 0.267,
    "effective_date": 0.2,
    "governing_law": 0.3,
    "term_description": 0.1,
    "has_termination_clause": 0.3,
    "has_confidentiality_clause": 0.6
  },
  "latency_p50_s": 16.49,
  "latency_p95_s": 54.54,
  "avg_cost_usd_per_doc": 0.0,
  "cost_usd_per_1000_docs": 0.0
}

## openrouter/openai/gpt-4o-mini / v1 / a_deterministic

{
  "file": "data/results/cloud/v1/a_deterministic.jsonl",
  "model": "openrouter/openai/gpt-4o-mini",
  "prompt_version": "v1",
  "config": "a_deterministic",
  "temperature": 0.0,
  "top_p": 1.0,
  "n_total": 10,
  "n_valid": 10,
  "valid_pct": 100.0,
  "n_corrected": 0,
  "corrected_pct": 0.0,
  "n_graded_against_golden": 10,
  "overall_field_accuracy": 0.852,
  "field_accuracy": {
    "agreement_type": 1.0,
    "parties_f1": 0.967,
    "effective_date": 0.8,
    "governing_law": 0.7,
    "term_description": 0.6,
    "has_termination_clause": 0.9,
    "has_confidentiality_clause": 1.0
  },
  "latency_p50_s": 2.81,
  "latency_p95_s": 5.62,
  "avg_cost_usd_per_doc": 0.000762,
  "cost_usd_per_1000_docs": 0.762
}

## openrouter/openai/gpt-4o-mini / v1 / b_creative

{
  "file": "data/results/cloud/v1/b_creative.jsonl",
  "model": "openrouter/openai/gpt-4o-mini",
  "prompt_version": "v1",
  "config": "b_creative",
  "temperature": 0.7,
  "top_p": 0.9,
  "n_total": 10,
  "n_valid": 10,
  "valid_pct": 100.0,
  "n_corrected": 0,
  "corrected_pct": 0.0,
  "n_graded_against_golden": 10,
  "overall_field_accuracy": 0.871,
  "field_accuracy": {
    "agreement_type": 1.0,
    "parties_f1": 1.0,
    "effective_date": 0.8,
    "governing_law": 0.7,
    "term_description": 0.7,
    "has_termination_clause": 0.9,
    "has_confidentiality_clause": 1.0
  },
  "latency_p50_s": 2.85,
  "latency_p95_s": 3.49,
  "avg_cost_usd_per_doc": 0.000429,
  "cost_usd_per_1000_docs": 0.429
}

## openrouter/openai/gpt-4o-mini / v2 / a_deterministic

{
  "file": "data/results/cloud/v2/a_deterministic.jsonl",
  "model": "openrouter/openai/gpt-4o-mini",
  "prompt_version": "v2",
  "config": "a_deterministic",
  "temperature": 0.0,
  "top_p": 1.0,
  "n_total": 10,
  "n_valid": 10,
  "valid_pct": 100.0,
  "n_corrected": 0,
  "corrected_pct": 0.0,
  "n_graded_against_golden": 10,
  "overall_field_accuracy": 0.897,
  "field_accuracy": {
    "agreement_type": 1.0,
    "parties_f1": 0.98,
    "effective_date": 0.8,
    "governing_law": 1.0,
    "term_description": 0.6,
    "has_termination_clause": 0.9,
    "has_confidentiality_clause": 1.0
  },
  "latency_p50_s": 2.92,
  "latency_p95_s": 3.23,
  "avg_cost_usd_per_doc": 0.000774,
  "cost_usd_per_1000_docs": 0.774
}

## openrouter/openai/gpt-4o-mini / v2 / b_creative

{
  "file": "data/results/cloud/v2/b_creative.jsonl",
  "model": "openrouter/openai/gpt-4o-mini",
  "prompt_version": "v2",
  "config": "b_creative",
  "temperature": 0.7,
  "top_p": 0.9,
  "n_total": 10,
  "n_valid": 10,
  "valid_pct": 100.0,
  "n_corrected": 0,
  "corrected_pct": 0.0,
  "n_graded_against_golden": 10,
  "overall_field_accuracy": 0.881,
  "field_accuracy": {
    "agreement_type": 1.0,
    "parties_f1": 0.967,
    "effective_date": 0.7,
    "governing_law": 1.0,
    "term_description": 0.6,
    "has_termination_clause": 0.9,
    "has_confidentiality_clause": 1.0
  },
  "latency_p50_s": 2.96,
  "latency_p95_s": 3.96,
  "avg_cost_usd_per_doc": 0.000778,
  "cost_usd_per_1000_docs": 0.778
}

