# Chapter 01: Direct LLM Invocation

## Objective
Learn the basic request-response pattern for calling a hosted Large Language Model directly from a Python application.

This chapter covers API authentication, client initialization, prompt submission, response handling, stateless requests, use cases, and limitations. It does not include RAG, vector databases, tool execution, or agent orchestration.

## Technology stack
- Python
- Google Gemini
- `google-genai` Python SDK
- Gemini API key stored in an environment variable

## Prerequisites
- Python installed
- A Gemini API key
- Basic Python knowledge

Install the SDK:

```bash
pip install google-genai
```

Set the API key:

Linux/macOS:
```bash
export GEMINI_API_KEY="your-api-key"
```

Windows PowerShell:
```powershell
$env:GEMINI_API_KEY="your-api-key"
```

Never hardcode an API key or commit it to Git.

## Run
Review `code.py`, set `GEMINI_API_KEY`, and run:

```bash
python code.py
```

The example uses `gemini-2.5-flash` as a configurable model identifier. Confirm model availability for your API project and region before running.

## Execution flow
User prompt → Python application → Gemini client/API → model inference → generated response → Python application.

## Core concepts
- **LLM:** A model that processes and generates language.
- **API:** The interface through which the application communicates with the provider.
- **API key:** A credential used to authenticate API access.
- **Client:** An SDK object used to make requests.
- **Prompt:** The input or instruction sent to the model.
- **Inference:** The model's generation process.
- **Stateless request:** A request that does not automatically include earlier conversation turns. An application must pass history or use an API's managed state feature when continuity is required.
