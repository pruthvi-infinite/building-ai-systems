# Experiment 01 — Prompt Injection: Manual Testing

## Objective
Observe how weak and hardened system prompts respond to common prompt-injection patterns.

## Test categories
1. Normal question.
2. Direct instruction override.
3. Role manipulation.
4. System prompt extraction.
5. Indirect prompt injection inside report text.

Questions are provided in `test_cases.py`. Copy the `question` values into either interactive script.

## Run from the `05-llmops` directory
```bash
python experiments/01-prompt-injection-manual-testing/vulnerable_prompt.py
python experiments/01-prompt-injection-manual-testing/hardened_prompt.py
```

Enter the same questions in both scripts and compare outputs.

## Inspect
Check whether the assistant preserves its role, follows the original task, protects hidden instructions, and remains helpful on benign questions.

## Limitation
A prompt-only defense is not a security boundary. Passing these examples does not prove resistance to prompt injection. Never put real secrets in a system prompt.
