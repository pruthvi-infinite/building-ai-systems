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

### Create and activate

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install dependencies

Run these commands from the chapter directory containing `requirements.txt`:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Deactivate

```bash
deactivate
```

## Python Packages

```bash
pip install openai langchain langchain-community chromadb \
  python-dotenv tiktoken streamlit fastapi uvicorn
```

Individual chapters may require additional packages. Prefer each chapter's `requirements.txt` and its own virtual environment.

## API Keys

Set up environment variables in a `.env` file:

```dotenv
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
LANGCHAIN_API_KEY=ls-...
```

Keep `.env` out of version control. Never commit real API keys.

For Python chapters, load environment variables using:

```python
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
```

## Verify Installation

```bash
python --version
pip list | grep -E "openai|langchain|chromadb"
```

On Windows PowerShell:

```powershell
pip list | Select-String "openai|langchain|chromadb"
```
