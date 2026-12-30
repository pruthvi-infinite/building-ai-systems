# Chapter 06 – Tool Calling: Prerequisites and Setup

## 1. Purpose and learning path

This chapter demonstrates model-driven tool calling using Python, LangChain, and Google Gemini. The Python host exposes a controlled set of tools, sends their schemas to the model, validates and executes approved requests, and returns tool results to the model.

The chapter includes the baseline implementation and four experiments:

1. **Baseline:** understand the basic tool-call request/execute/return cycle using three local tools.
2. **Experiment 01 – Multiple Tools:** register local and external integrations and let the model select tools.
3. **Experiment 02 – Tool Validation and Error Handling:** validate names and arguments, check configuration, and handle failures in a controlled way.
4. **Experiment 03 – Agent Execution Control:** add execution budgets, duplicate-call protection, partial-result preservation, graceful finalization, and metrics; then evaluate tool-selection efficiency.
5. **Experiment 04 – Answer-Quality Evaluation:** evaluate saved answers and expected tool-selection behavior. The final evaluation used local Ollama as the judge after Gemini quota failures.

## 2. Required software

| Software | Requirement | Purpose |
|---|---|---|
| Python | Python 3.10+; use a version compatible with installed packages | Run examples and evaluation scripts |
| pip | Current version recommended | Install Python dependencies |
| Git | Recommended | Version-control the chapter |
| VS Code or another Python IDE | Recommended | Edit and run the experiments |
| Google AI Studio API key | Required for Gemini-backed agent runs and Gemini judge option | Authenticate to Gemini |
| Ollama | Required only for the local-judge path in Experiment 04 | Run the `llama3.2:3b` judge locally |
| Terminal | Required | Create environments, install packages, run scripts and tests |
| Internet access | Required for Gemini and external integrations | Reach model and external API endpoints |

The project was exercised with Python 3.13 in the development environment. If you use another version, confirm compatibility with the package versions in the relevant requirements file.

## 3. Python virtual environment

Create and activate a virtual environment from the Chapter 06 root directory.

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

Install root dependencies:

```bash
python -m pip install -r requirements.txt
```

Verify the active interpreter:

```bash
python --version
python -m pip --version
```

Use the same active environment for installation, execution, and testing. Some experiment folders contain their own `requirements.txt`; when an experiment README specifies a separate environment or installation step, follow that experiment's instructions rather than assuming the root environment covers every dependency.

## 4. Python packages

The chapter-level `requirements.txt` includes the packages used by the root implementation and the optional local evaluation path:

| Package | Purpose |
|---|---|
| `langchain` | Tool abstractions and model/tool orchestration |
| `langchain-google-genai` | Gemini chat model integration |
| `langchain-ollama` | Ollama chat model integration for local judging |
| `python-dotenv` | Load local environment variables from `.env` |
| `requests` | HTTP requests to external APIs |
| `pytest` | Automated tests where the experiment includes tests |

Install with `python -m pip install -r requirements.txt`. Experiment-specific requirements may add or constrain packages further.

## 5. Gemini API configuration

Gemini is used by the agent examples to interpret user requests, select tools, and synthesize tool observations. It can also be selected as the Experiment 04 judge, subject to current model access and quota.

1. Create or access a Google AI Studio API key.
2. Store it in an untracked `.env` file in the directory from which the script loads environment variables.
3. Never hard-code or commit the key.

Example:

```env
GOOGLE_API_KEY=your_google_api_key
GEMINI_MODEL=your_available_gemini_model
```

The model name is configurable. Use a model currently available to your Google AI project and supported by the installed integration. Model names, access, and quotas can change; do not assume an example model identifier will remain available indefinitely.

## 6. Optional external integration credentials

| Integration | Environment variable | Required? | Purpose |
|---|---|---:|---|
| SerpApi | `SERP_API_KEY` | Optional for chapter setup; required for live SerpApi search | Google search through SerpApi |
| GitHub REST API | `GITHUB_TOKEN` | Optional for public read examples | Authenticated API requests and higher applicable rate limits |
| Open-Meteo | None | No key expected for demonstrated public endpoints | Geocoding and live weather |
| Wikipedia REST API | None | No key expected for demonstrated public endpoints | Article search and summary |

Example `.env`:

```env
GOOGLE_API_KEY=your_google_api_key
GEMINI_MODEL=your_available_gemini_model

# Optional external integrations
SERP_API_KEY=
GITHUB_TOKEN=
```

A GitHub token does not remove GitHub rate limits. Never commit real credentials. If an optional key is missing, the integration should return a controlled configuration outcome rather than exposing secrets or crashing the entire agent loop.

## 7. Ollama setup for Experiment 04

Experiment 04 uses a local LLM as the final answer-quality judge. The model used in the reported evaluation was `llama3.2:3b`. This judge is separate from the agent model: the agent can use Gemini while the evaluator uses Ollama locally.

### 7.1 Install Ollama

Download and install Ollama for your operating system from the official page:

- https://ollama.com/download

Follow the installer instructions for macOS, Windows, or Linux. On supported systems, the Ollama application/service provides a local model API. The default endpoint used by the evaluator is:

```text
http://localhost:11434
```

### 7.2 Download the judge model

Open a terminal and run:

```bash
ollama pull llama3.2:3b
```

Verify that the model is available:

```bash
ollama list
```

You should see `llama3.2:3b` in the installed model list.

### 7.3 Verify the model responds

```bash
ollama run llama3.2:3b
```

Enter a simple prompt and confirm that the model responds. Exit the interactive session when finished. Ensure the Ollama service remains running when you execute the evaluator.

### 7.4 Configure the evaluator

The evaluator defaults to the local model and endpoint shown below. Override them only when required by your setup:

```env
EVAL_JUDGE_MODEL=llama3.2:3b
OLLAMA_BASE_URL=http://localhost:11434
```

The Ollama judge path does not require `GOOGLE_API_KEY` or Gemini inference quota. It does require the Ollama runtime, the model download, and the Python `langchain-ollama` integration.

### 7.5 Hardware considerations

Ollama avoids hosted inference API request quotas for local inference; it does not provide unlimited compute. Performance and feasibility depend on available RAM/VRAM, CPU/GPU, model size, context length, disk space, concurrent workload, and thermal/power limits. A smaller local model may also judge nuanced answers differently from a larger hosted model.

## 8. Network access

The agent and optional hosted evaluator may require outbound HTTPS access to:

- Google Gemini services.
- `serpapi.com` when SerpApi is used.
- Open-Meteo geocoding and forecast services.
- Wikipedia REST endpoints.
- GitHub REST API.

The Ollama evaluator communicates with the local Ollama service by default. Corporate proxies, firewalls, DNS restrictions, TLS inspection, provider outages, and rate limits can affect hosted integrations. Passing local unit tests does not prove that a live provider is reachable.

## 9. Running the chapter and experiments

Start with the root implementation:

```bash
python main.py
```

Then follow each experiment's own README for its working directory, dependencies, environment variables, and exact command. The experiment folders are self-contained learning stages and do not all share one run command or dependency file.

| Stage | What to run / review | Notes |
|---|---|---|
| Root baseline | `python main.py` from chapter root | Three local tools; Gemini configuration required for model interaction |
| Experiment 01 | Follow `experiments/01-multiple-tools/README.md` | Multiple local and external tools |
| Experiment 02 | Follow `experiments/02-tool-validation-and-errors/README.md` | Includes validation/error handling and its own test/dependency guidance |
| Experiment 03 | Follow `experiments/03-agent-execution-control/README.md` | Execution control and efficiency evaluation scripts |
| Experiment 04 | Follow `experiments/04-answer-quality-evaluation/README.md` | Evaluates the saved Experiment 03 dataset; choose Gemini or Ollama judge path |

Do not assume that running Experiment 04 will rerun the agent. It evaluates the saved Experiment 03 answers and tool-selection records.

## 10. Experiment 04: evaluator prerequisites and result integrity

Before running the answer-quality evaluator, confirm:

- The Experiment 03 three-configuration source CSV is present in the Experiment 04 directory.
- The selected judge dependencies are installed.
- For Gemini: `GOOGLE_API_KEY`, a currently available Gemini model, and sufficient quota are configured.
- For Ollama: the Ollama service is running and `llama3.2:3b` is downloaded.
- The selected output CSV is separate from the source input CSV.

The evaluator checkpoints successful rows and can resume according to its implementation. Historical failed attempts may remain in an append-style output file. For reported averages, include only successful judge rows (`judge_status=success`); do not count failed attempts as zero scores.

The final reported Ollama evaluation contains 150 successful judged answers (50 per configuration). Factual accuracy was scored only for the 30 answers per configuration with reference points. Dynamic answers were not factually scored because raw live tool observations were not retained in the source dataset.

## 11. Rate-limit concepts and troubleshooting

Common provider limits include:

| Abbreviation | Meaning |
|---|---|
| RPM / RPD | Requests per minute / requests per day |
| TPM / TPD | Tokens per minute / tokens per day |
| ITPM / OTPM | Input tokens per minute / output tokens per minute |
| ASH / ASD | Audio seconds per hour / audio seconds per day, where supported |

Providers expose different limit dimensions and headers. A `429` response must be inspected to identify the actual limit. A pacing delay may reduce burst pressure on RPM or TPM; it cannot replenish an exhausted daily request or token quota. During this project, repeated Gemini `429 RESOURCE_EXHAUSTED` quota failures interrupted judging, which motivated the local Ollama judge path.

| Symptom | What to check |
|---|---|
| `ModuleNotFoundError` for a LangChain integration | Activate the intended environment and install the correct root or experiment requirements |
| Gemini authentication error | Check `GOOGLE_API_KEY`, `.env` loading, and model access |
| Gemini `429 RESOURCE_EXHAUSTED` | Inspect whether the limit is per-minute, per-day, or token-based; avoid tight retry loops |
| Ollama connection refused | Start/restart the Ollama application/service and verify `http://localhost:11434` |
| Ollama model not found | Run `ollama pull llama3.2:3b`, then verify with `ollama list` |
| Ollama is slow or fails under load | Check RAM/VRAM, CPU/GPU availability, model size, context length, and concurrency |
| SerpApi configuration error | Set `SERP_API_KEY` when live search is required |
| GitHub 403/429 | Inspect rate-limit details and reset information; a token does not remove limits |
| Open-Meteo cannot resolve a place | Try a more widely recognized nearby town and district; do not invent coordinates |
| Tests pass but live API fails | Investigate credentials, network, provider status, quota, and request parameters separately |

## 12. Security and repository hygiene

- Keep `.env` out of Git; commit only placeholder values in `.env.example` if used.
- Never print or expose API keys, access tokens, or authorization headers.
- Use least-privilege credentials.
- Keep the tool registry explicit and do not dynamically execute arbitrary model-supplied function names.
- Treat user input and external tool output as untrusted data.
- Do not expose internal stack traces or secrets in model-visible tool messages.
- Test success and failure paths, including malformed input, missing credentials, timeouts, 403, 404, and 429 responses.
- Require host-side authorization and approval gates for consequential actions.

## 13. Before moving to production

The experiments establish learning patterns, not a complete production framework. A production agent should additionally consider per-tool timeouts, cancellable asynchronous execution, classified retries with backoff and jitter, idempotency for side effects, token/cost budgets, per-user quotas, concurrency control, output-size limits, tracing, audit logs, authorization independent of model judgment, and human approval for high-impact actions.
