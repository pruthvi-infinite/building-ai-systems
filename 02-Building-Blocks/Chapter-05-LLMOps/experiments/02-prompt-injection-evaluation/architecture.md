# Architecture — Automated Evaluation

```text
test_cases.py -> dataset.py -> LangSmith Dataset
                                  |
                                  v
                            client.evaluate()
                                  |
                    +-------------+-------------+
                    |                           |
                    v                           v
              Vulnerable target            Hardened target
                    |                           |
                    v                           v
                  Gemini                      Gemini
                    |                           |
                    +-------------+-------------+
                                  |
                                  v
                         security_evaluator
                                  |
                                  v
                         LangSmith experiments
```

LangSmith stores examples, target runs, evaluator feedback, and experiment comparisons.
