# Chapter 04 – Prompt Pipelines with LangChain and Ollama

## Overview
A prompt pipeline connects prompt construction, an LLM, and output processing into a reusable execution flow. This chapter uses **Ollama with your local `llama3.2:3b` model** and introduces the architecture choice between local inference and a cloud-hosted model API.

## Learning objectives
- Explain prompt pipelines and component composition.
- Build prompts with `ChatPromptTemplate`.
- Connect LangChain to a local model with `ChatOllama`.
- Compose stages with LangChain Expression Language (LCEL).
- Parse output with `StrOutputParser`.
- Compare local and cloud inference, including cost, privacy, quality, latency, scale, and operations.

## Architecture
```text
User input -> ChatPromptTemplate -> ChatOllama -> Ollama API (localhost:11434)
           -> llama3.2:3b inference -> StrOutputParser -> response
```
LangChain orchestrates the pipeline; Ollama manages the local runtime and model serving; the model generates the response.

## Prerequisites
1. Python 3.10+.
2. Ollama installed and running.
3. `llama3.2:3b` downloaded.
4. A Python virtual environment.

See the repository root `prerequisites.md` for OS-specific installation and setup. Verify:
```bash
ollama list
ollama run llama3.2:3b
```
Exit the interactive session with `/bye`.

## Setup
Run commands from this chapter directory.

**Windows PowerShell**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:
```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` (PowerShell: `Copy-Item .env.example .env`; macOS/Linux: `cp .env.example .env`). The sample points to your local Ollama server; no cloud key is needed.

Run:
```bash
python code.py
```
Ensure Ollama is running. Deactivate the environment with `deactivate` when finished.

## Core implementation
```python
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama

load_dotenv()
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a clear and practical technical educator."),
    ("human", "Explain {topic} for {audience} in a {style} style.")
])
llm = ChatOllama(model="llama3.2:3b", temperature=0.3)
chain = prompt | llm | StrOutputParser()
answer = chain.invoke({"topic": "Prompt Engineering", "audience": "software engineers", "style": "simple and practical"})
print(answer)
```

## Key concepts
**Prompt pipeline:** reusable stages for input preparation, prompt construction, model invocation, and response processing.

**LCEL:** compositional interface for connecting runnables. `prompt | llm | parser` passes each stage's output to the next.

**Ollama vs model vs LangChain:** Ollama is the runtime/server; `llama3.2:3b` is the model; `ChatOllama` is LangChain's integration; LangChain orchestrates application steps.

## Local LLM vs cloud LLM
| Dimension | Local inference (Ollama) | Cloud provider |
|---|---|---|
| Execution | Your computer or infrastructure | Provider-managed infrastructure |
| Setup | Install runtime and download weights | Account/API access and integration |
| Hardware | You provide CPU/GPU/RAM/storage | Provider supplies serving compute |
| Cost | Hardware, power, operations; usually no per-token provider bill | Commonly usage, subscription, or contract pricing |
| Data path | Can remain local if the whole application is configured locally | Prompts are sent to provider service |
| Internet | Not needed for inference after setup | Usually required |
| Scaling | You plan and operate capacity | Provider offers managed scaling options |
| Maintenance | You manage runtime, model and host | Provider manages serving; you manage integration |
| Choice | Runtime-supported models and hardware | Provider's hosted catalog |

Neither is universally better. Decide using data classification, required quality, latency, expected volume, availability, cost, and operational capability. A hybrid architecture can route selected tasks to local or cloud models.

### Local inference – advantages
- Can keep inference within infrastructure you control.
- Can work offline after downloads.
- No provider API key for a local endpoint.
- Useful for learning, prototyping, and controlled workloads.
- Allows experimentation with open-weight models.

### Local inference – limitations
- You own hardware, patching, security, monitoring, availability, and scaling.
- Larger models need more memory and may be slow without suitable GPU acceleration.
- Throughput and concurrency are limited by your capacity.
- Quality and capabilities vary by model.
- Model weights consume disk; review model licenses and usage terms.

### Cloud inference – advantages
- No need to procure or operate inference hardware.
- Access to hosted and specialized models.
- Provider-managed serving and scaling options.
- Often a quick path to production integrations.

### Cloud inference – limitations
- Usage costs can grow with token volume.
- Requires network and provider availability.
- Data governance, retention, residency, and contracts need assessment.
- Provider limits, pricing, model catalog, and APIs can change.
- Less control over underlying serving infrastructure.

## Troubleshooting
- **Connection refused:** start Ollama; check `http://localhost:11434`.
- **Model not found:** run `ollama pull llama3.2:3b`, then `ollama list`.
- **Slow response:** inspect RAM/VRAM and competing workloads; reduce prompt/context or choose a smaller model.
- **Import error:** activate `.venv` and reinstall `requirements.txt`.
- **Wrong model tag:** use the exact tag shown by `ollama list`.

## Files
`code.py` interactive pipeline; `SUMMARY.md` concepts and advanced topics; `architecture.md` design; `interview.md` questions; `revision.md` quick notes; `requirements.txt` dependencies; `.env.example` local configuration.

## Next chapter
Chapter 05 covers LLMOps and LangSmith: tracing, observability, evaluation, debugging, and improving LLM applications.
