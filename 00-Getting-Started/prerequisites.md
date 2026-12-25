# Prerequisites

Before diving into the chapters, ensure you have the following installed and configured.

## Software

- Python 3.10 or higher
- pip or uv package manager
- Git
- VS Code (or your preferred IDE)
- Docker (optional, for containerized deployments)

## Python Virtual Environment

Create an isolated virtual environment for each chapter or project to keep dependencies separate.

### Create a virtual environment

**Windows:**

```powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install packages inside the activated environment

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Run the install command from the chapter directory containing its `requirements.txt`.

### Deactivate the virtual environment

```bash
deactivate
```

Activate the environment again whenever you return to work on that chapter.

## Python Packages

The following packages are common examples used across the handbook. Individual chapters may require additional packages or different integrations.

```bash
pip install openai langchain langchain-community chromadb \\
  python-dotenv tiktoken streamlit fastapi uvicorn
```

Install chapter-specific dependencies from that chapter's `requirements.txt` when available. Avoid installing every package into one shared environment if chapters use different versions.

## API Keys

Set up your environment variables in a `.env` file:

```bash
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
LANGCHAIN_API_KEY=ls-...
```

Keep `.env` out of version control. Add `.env` to your `.gitignore` file and never commit real API keys.

## Verify Installation

```bash
python --version
pip list | grep -E "openai|langchain|chromadb"
```

On Windows PowerShell, use:

```powershell
pip list | Select-String "openai|langchain|chromadb"
```
