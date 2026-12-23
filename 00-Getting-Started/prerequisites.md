# Prerequisites

Before diving into the chapters, ensure you have the following installed and configured.

## Software

- Python 3.10 or higher
- pip or uv package manager
- Git
- VS Code (or your preferred IDE)
- Docker (optional, for containerized deployments)

## Python Packages

```bash
pip install openai langchain langchain-community chromadb \
  python-dotenv tiktoken streamlit fastapi uvicorn
```

## API Keys

Set up your environment variables in a `.env` file:

```bash
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
LANGCHAIN_API_KEY=ls-...
```

## Verify Installation

```bash
python --version
pip list | grep -E "openai|langchain|chromadb"
```
