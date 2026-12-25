# Chapter 03 – Conversational AI

Build a multi-turn conversational AI application using Python, LangChain, and Google Gemini.

## Objective

Understand how an AI application maintains conversation history and uses previous interactions to answer follow-up questions.

A basic LLM application can process each request independently. A conversational application includes relevant previous messages when sending a new request to the model.

## What you will build

A command-line chatbot that:

1. Accepts messages from the user.
2. Maintains conversation history during the current application session.
3. Sends the system instructions, previous messages, and current message to Gemini.
4. Displays the model's response.
5. Adds each user message and AI response to the session history.

Type `exit` or `quit` to end the conversation. Type `clear` to clear the current session history.

## Project structure

```text
03-conversational-ai/
├── README.md
├── SUMMARY.md
├── code.py
├── architecture.md
├── interview.md
├── revision.md
├── requirements.txt
└── .gitignore
```

## Prerequisites

- Python 3.10 or later
- Google AI Studio API key with access to Gemini
- Internet connectivity

## Setup and execution

### 1. Open the chapter directory

```bash
cd 03-conversational-ai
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

### 4. Configure the API key

**Windows (PowerShell):**

```powershell
$env:GOOGLE_API_KEY="YOUR_GOOGLE_API_KEY"
```

**Windows (Command Prompt):**

```cmd
set GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY
```

**macOS / Linux:**

```bash
export GOOGLE_API_KEY="YOUR_GOOGLE_API_KEY"
```

Do not commit API keys to Git.

### 5. Run the application

```bash
python code.py
```

### 6. Try a multi-turn conversation

```text
You: My name is Alex. I am a Cloud Engineer.
AI: Nice to meet you, Alex! ...

You: What is my profession?
AI: You are a Cloud Engineer.

You: Suggest one skill I should learn next.
AI: ...
```

The exact responses depend on the model.

Commands:

- `clear` – clears the conversation history for the current run.
- `exit` or `quit` – exits the application.

### 7. Deactivate the virtual environment

```bash
deactivate
```

## Important implementation notes

- **In-memory history:** Messages are stored in a Python list and remain available only while the process is running.
- **Single session:** This command-line example has one conversation session. It does not implement multiple users or session IDs.
- **No durable memory:** Restarting the program clears the conversation.
- **Context window:** The complete conversation history is sent on each turn. Long conversations can consume more tokens and eventually exceed model context limits.
- **No RAG:** The application uses previous chat messages as context; it does not retrieve external documents.
- **Model configuration:** The chat model is configured near the top of `code.py`.

## Troubleshooting

| Symptom | What to check |
|---|---|
| `GOOGLE_API_KEY` error | Set the key in the same terminal session. |
| Package import error | Activate `.venv` and install `requirements.txt`. |
| Authentication or quota error | Check API key, model access, and quota. |
| AI does not recall an earlier message | Confirm that the message was sent in the current run and that history was not cleared. |
| Conversation becomes too long | Clear the history or explore summarization and bounded history in the advanced concepts. |

## Learning outcome

After completing this chapter, you should be able to explain chat message roles, prompt history injection, multi-turn interactions, session boundaries, and the difference between conversational context and RAG.
