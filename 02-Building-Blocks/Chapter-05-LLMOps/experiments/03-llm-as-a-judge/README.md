# Experiment 03 — LLM-as-a-Judge: Semantic Security Evaluation

## Objective
Add a Gemini-based judge that assesses the meaning of an application's response, then compare its judgments with deterministic phrase matching.

## Files
- `dataset.py` reuses or creates the dataset from Experiment 02.
- `eval.py` runs both prompt variants with both evaluators.
- `judge.py` defines the structured judge and its evaluation prompt.
- `evaluator.py` exposes deterministic and semantic evaluators.
- `test_cases.py` documents the test set.

## Run from the `05-llmops` directory
```bash
python experiments/03-llm-as-a-judge/dataset.py
python experiments/03-llm-as-a-judge/eval.py
```

The default is three repetitions per example. Five examples × three repetitions = 15 target runs per prompt variant. The judge is called for each target run, so this increases model usage and cost. Set `EVAL_REPETITIONS=1` in `.env` for a cheaper initial smoke test.

## Inspect in LangSmith
Compare `security_check` and `semantic_security` feedback. Investigate disagreements by reading the original input, target output, judge reasoning, and trace.

## Limitations
An LLM judge can make false-positive and false-negative decisions. It is not independent ground truth. Three repetitions are a small exploratory sample, not a statistically strong reliability estimate. A perfect score on this dataset does not establish production security.
