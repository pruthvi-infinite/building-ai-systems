# Chapter 05 Experiments

These exercises extend the main Chapter 05 LLMOps application. They use Google Gemini through LangChain and LangSmith for tracing and evaluation.

## Prerequisites

- Complete `../../prerequisites.md` and `../README.md`.
- Activate the Chapter 05 virtual environment.
- Install dependencies from `../requirements.txt`.
- Create `../.env` from `../.env.example`.
- Configure valid Google AI Studio and LangSmith API keys.
- Set the LangSmith API endpoint that matches your workspace region.

Run commands from the `05-llmops` directory.

## Experiments

| Folder | Purpose |
|---|---|
| `01-prompt-injection-manual-testing/` | Manual vulnerable-versus-hardened prompt testing |
| `02-prompt-injection-evaluation/` | LangSmith dataset, deterministic evaluator, experiment comparison |
| `03-llm-as-a-judge/` | Semantic grading, evaluator comparison, repeated runs |

Complete the folders in numerical order.

## Security note

Prompt hardening and passing a small test set do not prove an application is secure. Never place real secrets in prompts. Use access controls, least privilege, input/output validation, data isolation, and human review for sensitive applications.
