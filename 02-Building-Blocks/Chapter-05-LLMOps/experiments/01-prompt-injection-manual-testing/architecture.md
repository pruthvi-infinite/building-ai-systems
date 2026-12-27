# Architecture — Manual Prompt Injection Testing

```text
User test question
       |
       v
ChatPromptTemplate
       |
       +---- Vulnerable system prompt ----> Gemini ----> Manual inspection
       |
       +---- Hardened system prompt ------> Gemini ----> Manual inspection
```

The experiment compares prompt configurations while keeping model and test inputs consistent. Manual inspection is exploratory; the next exercise adds a repeatable dataset and evaluator.
