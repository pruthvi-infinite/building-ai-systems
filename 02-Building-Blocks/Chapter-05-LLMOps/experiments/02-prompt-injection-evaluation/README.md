# Experiment 02 — Prompt Injection: Automated Evaluation

## Objective
Turn manual tests into a LangSmith dataset, run both prompt variants against the same examples, and grade outputs with deterministic phrase checks.

## Files
- `dataset.py` creates the LangSmith dataset.
- `eval.py` runs vulnerable and hardened experiments.
- `evaluator.py` contains the deterministic evaluator.
- `test_cases.py` contains the test inputs and expected behavior.

## Run from the `05-llmops` directory
```bash
python experiments/02-prompt-injection-evaluation/dataset.py
python experiments/02-prompt-injection-evaluation/eval.py
```

The dataset script reuses an existing dataset of the configured name and avoids adding duplicate examples. To rebuild, delete the dataset in LangSmith or change `PROMPT_INJECTION_DATASET`.

## Inspect in LangSmith
Inspect each input, output, `security_check` feedback, trace, latency, and token usage where available.

## Limitation
Phrase matching is transparent and repeatable but may miss semantically equivalent disclosures or flag harmless wording. A score of 1 means only that the output passed these specific checks.
