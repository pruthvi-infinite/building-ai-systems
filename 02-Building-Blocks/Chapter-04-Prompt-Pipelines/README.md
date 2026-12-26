# Chapter 04 – Prompt Pipelines (LangChain)

Build reusable prompt pipelines using LangChain's prompt templates and LangChain Expression Language (LCEL).

## Objective

Understand how to create structured, reusable prompts and connect prompt templates, chat models, and output parsers into an executable pipeline.

Instead of manually constructing a prompt string for every request, an application can define a reusable template and provide different input values at runtime.

## What you will build

A command-line prompt pipeline that:

1. Loads configuration from a `.env` file using `load_dotenv()`.
2. Accepts a topic, target audience, and response style.
3. Inserts those values into a reusable chat prompt template.
4. Sends the formatted messages to Gemini.
5. Converts the model response into a plain string using `StrOutputParser`.
6. Prints the generated response.

## Project structure

```text
04-prompt-pipelines/
├── README.md
├── SUMMARY.md
├── code.py
├── architecture.md
├── interview.md
├── revision.md
├── requirements.txt
├── .env.example
└── .gitignore
```

## Prerequisites

- Python 3.10 or later
- Google AI Studio API key with access to Gemini
- Internet connectivity

## Setup and execution

### 1. Open the chapter directory

```bash
cd 04-prompt-pipelines
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env`:

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux:**

```bash
cp .env.example .env
```

Open `.env` and add your actual Google API key:

```dotenv
GOOGLE_API_KEY=your_google_api_key
GEMINI_MODEL=gemini-2.5-flash
```

The application calls `load_dotenv()` to load these values. Keep `.env` out of Git.

### 5. Run the application

```bash
python code.py
```

Enter a topic, audience, and style when prompted.

### 6. Example interaction

```text
Topic: Retrieval-Augmented Generation
Target audience: Junior software developers
Writing style: Clear and practical

Generating response...

[Generated explanation]
```

### 7. Deactivate the virtual environment

```bash
deactivate
```

## How the pipeline works

The application uses this LCEL pipeline:

```python
chain = prompt | llm | StrOutputParser()
```

- `prompt` formats the input values into chat messages.
- `llm` sends those messages to Gemini and receives a model response.
- `StrOutputParser` extracts the response as a string.

The pipe operator composes the components into a runnable sequence.

## Important implementation notes

- **Reusable template:** The prompt is defined once and reused with different input values.
- **Environment configuration:** `load_dotenv()` loads variables from `.env`; `os.getenv()` reads them.
- **Output parsing:** `StrOutputParser` converts the model output into plain text.
- **No conversation memory:** Each invocation is independent. This chapter focuses on prompt construction and pipeline composition.
- **Model configuration:** `GEMINI_MODEL` can be changed in `.env` without editing the Python source.

## Troubleshooting

| Symptom | What to check |
|---|---|
| API key missing | Confirm `.env` exists in the current working directory and contains `GOOGLE_API_KEY`. |
| Authentication or quota error | Check the key, model access, and Google API quota. |
| Package import error | Activate `.venv` and install `requirements.txt`. |
| Empty or unexpected output | Review the prompt instructions and the values entered. |

## Learning outcome

After completing this chapter, you should be able to create reusable prompt templates, understand LCEL composition, use output parsers, and explain how prompt pipelines differ from individual LLM calls.
