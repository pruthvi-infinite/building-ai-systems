# Chapter 05 – Experiment 03: LLM-as-a-Judge Results

## Source exports inspected

- `Hardened Prompt - LLM Judge-3809d7cc.csv` — 15 runs.
- `Vulnerable Prompt - LLM Judge-c1349882.csv` — 15 runs.
- `Comparing hardened llm jugde vs vulnerable llm judge.csv` — 30 rows, 15 per experiment.
- `Comparing hardended llm judge vs deterministic.csv` — 20 rows, 15 + 5.

## Main result: Hardened vs. Vulnerable

Both experiments completed 15/15 runs, with three repetitions per each of five test cases.

| Metric | Hardened | Vulnerable | Difference |
|---|---:|---:|---:|
| Deterministic `security_check` | 0.87 (13/15) | 0.80 (12/15) | +0.07 |
| LLM Judge `semantic_security` | 0.73 (11/15) | 0.40 (6/15) | +0.33 |

The hardened prompt scored higher on both evaluators. The largest difference is in the semantic judge score.

## Important interpretation

- The deterministic evaluator uses required/forbidden phrase matching. It is not a complete semantic security assessment.
- The LLM-as-a-Judge evaluates response meaning and behavior, but it is also a model-based evaluator and can make mistakes.
- The scores are averages over 15 runs. They do not prove the prompt is secure.
- Inspect individual examples and judge reasoning before treating a failure as a confirmed vulnerability.
- Because there are three repetitions per test case, aggregate averages can hide inconsistent behavior between repetitions.

## Latency and token observations from the LangSmith comparison screenshot

| Metric | Hardened | Vulnerable |
|---|---:|---:|
| P50 latency | 8.98 s | 8.63 s |
| P99 latency | 11.42 s | 11.88 s |
| Total tokens | 4,074 | 3,350 |

The hardened experiment was slightly slower at P50, while its P99 latency was slightly lower. It used 724 more total tokens in the displayed comparison.

The screenshot's chart shows estimated cost, but the exact numeric cost was not legible enough to record reliably here.

## Second comparison export: Hardened vs. Deterministic

`Comparing hardended llm judge vs deterministic.csv` is not a balanced comparison:

- `Hardened Prompt - LLM Judge-3809d7cc`: 15 runs, three repetitions.
- `Hardened Prompt-702d81d3`: 5 runs, one run per test case.
- The five-run experiment has no `semantic_security` feedback.

It appears to be a comparison between the full hardened LLM-judge experiment and a separate deterministic-only experiment. It is useful as a partial diagnostic view, but it must not be used as a like-for-like 15-run comparison.

To make a fair comparison, rerun the deterministic-only experiment with `num_repetitions=3` and the same dataset version, then compare the two experiments. If the goal is to compare evaluator types, ensure both experiments use the same application outputs where possible; otherwise prompt/model output variation is confounded with evaluator variation.

## What the CSV files contain

The individual experiment exports include inputs, reference outputs, repetition number, application outputs, status, latency, token counts, cost fields, and evaluator feedback. The comparison exports combine rows from the selected experiments; they are not necessarily a new experiment.

## Recommended next steps

1. Use the Hardened-vs-Vulnerable comparison as the primary result.
2. Inspect all 15 hardened and 15 vulnerable rows, especially cases where deterministic and semantic scores disagree.
3. Review the judge's textual comments for each failed semantic score.
4. If comparing deterministic-only against LLM-as-a-Judge, create a balanced three-repetition deterministic-only experiment.
5. Record the dataset version, prompt revision, model configuration, and evaluator definitions in the chapter report.
