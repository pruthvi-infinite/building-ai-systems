# Architecture — LLM-as-a-Judge Evaluation

```text
LangSmith dataset
       |
       v
client.evaluate() with repetitions
       |
       +-------------------------------+
       |                               |
       v                               v
Vulnerable target                 Hardened target
       |                               |
       v                               v
     Gemini                          Gemini
       |                               |
       +---------------+---------------+
                       |
                       v
               Application output
                       |
          +------------+------------+
          |                         |
          v                         v
 Deterministic evaluator      Semantic evaluator
          |                         |
          |                   Judge prompt + Gemini
          |                         |
          +------------+------------+
                       |
                       v
             LangSmith experiment
```

The target model generates the application response. A separate judge call evaluates its meaning. Both evaluators send feedback to LangSmith. Repetitions rerun each dataset example to expose observed variability.
