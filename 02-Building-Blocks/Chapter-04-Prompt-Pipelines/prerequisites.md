# Building AI Systems – Prerequisites

Shared setup for the handbook. Individual chapters may add dependencies.

## Core software
- Python 3.10 or newer and pip
- Git and an IDE such as Visual Studio Code
- Ollama for local model runtime (used in Chapter 04)
- Internet access to download installers, packages, and model weights; local inference can work offline after setup

## Python setup
Verify `python --version` and `python -m pip --version`.

Create a virtual environment in the chapter folder:

**Windows PowerShell**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
If activation is blocked, use Command Prompt: `.venv\Scripts\activate.bat`.

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Then run:
```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```
Deactivate with `deactivate`.

## Install Ollama
Ollama is a runtime that downloads, manages, and serves supported language models on your computer or self-managed infrastructure. It exposes an API that applications such as LangChain can call.

Download an installer for macOS, Windows, or Linux from [ollama.com/download](https://ollama.com/download).

Official command-line options:

**macOS / Linux**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

**Windows PowerShell**
```powershell
irm https://ollama.com/install.ps1 | iex
```

On macOS and Windows, open the Ollama application after installation. On Linux, start the service with `ollama serve` if it is not already running.

### Download and verify the Chapter 04 model
```bash
ollama pull llama3.2:3b
ollama list
ollama run llama3.2:3b
```
Enter `/bye` to leave the interactive chat. Check the local API:
```bash
curl http://localhost:11434/api/tags
```
Default local API: `http://localhost:11434`. If it is unreachable, confirm the Ollama app/service is running. Model downloads require disk space; inference uses RAM and, where supported, GPU memory. Speed depends on hardware, model size/quantization, context length, and concurrent workload. Review the [Ollama hardware guidance](https://docs.ollama.com/gpu) before selecting larger models.

## Cloud LLM prerequisites
Cloud models are accessed through provider APIs. Depending on the provider, you may need an account, API key, billing configuration, network access, and a provider-specific SDK. Never commit credentials. Chapter 04 uses local Ollama and does not require a cloud API key.

## Environment variables
For chapters that need configuration, copy `.env.example` to `.env`:
```bash
cp .env.example .env
```
Windows PowerShell:
```powershell
Copy-Item .env.example .env
```
Load values in Python:
```python
from dotenv import load_dotenv
import os
load_dotenv()
setting = os.getenv("SETTING_NAME")
```
Do not commit `.env`, API keys, or credentials.

## Suggested `.gitignore`
```gitignore
.venv/
venv/
__pycache__/
*.py[cod]
.env
.env.*
!.env.example
chroma_store/
```

## Verify
```bash
python --version
python -m pip --version
ollama --version
ollama list
```
For Chapter 04, confirm `llama3.2:3b` appears in the model list and responds to `ollama run llama3.2:3b`.

## Official references
- [Ollama downloads](https://ollama.com/download)
- [Ollama quickstart](https://docs.ollama.com/quickstart)
- [Ollama FAQ](https://docs.ollama.com/faq)
- [LangChain ChatOllama reference](https://reference.langchain.com/python/langchain-ollama/chat_models/ChatOllama)
