# Chapter 05 – Quick Revision: LLMOps and LangSmith

## Core idea
LLMOps applies operational practices to LLM applications: tracing, debugging, evaluation, reliability, privacy, and continuous improvement.

## Component roles
- Google Gemini: model inference.
- LangChain: application orchestration and model integration.
- LangSmith: tracing, debugging, and evaluation.

## Key environment variables
```env
GOOGLE_API_KEY=...
GEMINI_MODEL=gemini-2.5-flash
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=...
LANGSMITH_PROJECT=...
```

The project name comes from `.env`; do not hardcode it in Python.

## Tracing vs evaluation
- Tracing: what happened during execution?
- Evaluation: how good was the generated output?

## Trace inspection checklist
- Input and output
- Run hierarchy
- Latency
- Errors and status
- Relevant metadata and tags

## Security reminders
- Do not commit `.env`.
- Do not send secrets or sensitive personal data in prompts.
- Remember that traces may store inputs and outputs.
- Use representative, non-sensitive test data.

## Remember
A successful model call is not proof of a correct answer. Use evaluation datasets and explicit criteria to assess quality.
