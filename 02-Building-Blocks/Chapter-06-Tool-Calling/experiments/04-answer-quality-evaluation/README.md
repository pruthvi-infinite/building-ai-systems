# Experiment 04 – Answer-Quality Evaluation

## Objective

Experiment 03 measured tool-selection efficiency across three agent configurations. Experiment 04 evaluates whether reduced tool usage preserves answer quality.

This experiment evaluates the **saved results** from Experiment 03. It does not rerun the agent or its external tools.

Two LLM-judge execution paths are maintained:

1. **Gemini (hosted API):** `answer_quality_eval.py`
2. **Ollama (local model):** `answer_quality_eval_ollama.py`

Both scripts use the same input dataset and evaluation rubric, but they use different model runtimes and can produce different scores. 

## Folder structure

The experiment directory is organized as follows:

```text
04-answer-quality-evaluation/
├── __pycache__/
├── results/
│   ├── tool_selection_quality_ollama_results.csv
│   └── tool_selection_quality_results.csv  
├── answer_quality_eval_ollama.py
├── answer_quality_eval.py
├── rate_limit.py
├── README.md
└── tool_selection_results_3configs.csv
```

- `answer_quality_eval.py`: Gemini-based LLM judge.
- `answer_quality_eval_ollama.py`: corrected local Ollama-based LLM judge. Use this filename for the Ollama command below.
- `rate_limit.py`: request-pacing helper imported by the Gemini evaluator.
- `tool_selection_results_3configs.csv`: saved Experiment 03 answers and tool-selection data used as input.

Keep the two judge scripts and their output CSVs separate. Do not use the same output filename for both providers.

## Configurations evaluated

| Configuration | System instructions | Temperature |
|---|---|---:|
| A – Original | Original instructions | 0.7 |
| B – Revised | Revised instructions | 0.7 |
| C – Revised + lower temperature | Revised instructions | 0.0 |

## Prerequisites

- Python 3.10+ (or the Python version already used by the Chapter 06 environment).
- Chapter 06 virtual environment activated.
- `tool_selection_results_3configs.csv` available in this directory.
- Dependencies for the selected judge path installed.
- For Gemini: a valid Google API key and an accessible Gemini model/quota.
- For Ollama: Ollama installed and running, with the judge model downloaded.

Install the common dependencies:

```bash
pip install -U pandas python-dotenv langchain-core
```

Install the Gemini integration:

```bash
pip install -U langchain-google-genai
```

Install the Ollama integration:

```bash
pip install -U langchain-ollama
```

If the Chapter 06 project has a shared pinned `requirements.txt`, use that instead of independently upgrading packages.

## Input dataset

Both scripts read the same Experiment 03 source file by default:

```text
tool_selection_results_3configs.csv
```


**Run every command from the experiment root directory** (`04-answer-quality-evaluation`). 
---

# Option 1 – Run with Gemini (hosted API)

## 1. Gemini setup

The Gemini evaluator requires:

- `answer_quality_eval.py`
- `rate_limit.py` in the same experiment directory
- `langchain-google-genai`
- A valid `GOOGLE_API_KEY`
- A Gemini model available to the Google AI project/account

Add the following to the experiment `.env` file, or export the variables in the shell:

```env
GOOGLE_API_KEY=your_google_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
EVAL_JUDGE_MODEL=gemini-3.5-flash-lite
```

Do not commit `.env` or API keys to Git.

`EVAL_JUDGE_MODEL` takes precedence over `GEMINI_MODEL`. If `EVAL_JUDGE_MODEL` is not set, the script falls back to `GEMINI_MODEL`, then to `gemini-3.5-flash-lite`.

The model name above is an example/default used in this experiment. Use a model that is currently available to your account.

## 2. Run a Gemini pilot

Run a small pilot first:

```bash
EVAL_MAX_ROWS=5 python3 answer_quality_eval.py
```

## 3. Run the full Gemini evaluation

```bash
python3 answer_quality_eval.py
```

The script checkpoints successful rows and resumes by skipping rows already marked `judge_status=success` in the selected output CSV.

### Gemini output

The output filename is:

```text
tool_selection_quality_results.csv
```

### Gemini rate-limit handling

The Gemini evaluator imports `wait_for_slot` from `rate_limit.py`. This helper paces requests to reduce bursts and help control requests per minute.

Pacing does **not** replenish an exhausted daily request quota or daily token quota. During this project, Gemini returned `429 RESOURCE_EXHAUSTED` errors when free-tier daily request quota was exhausted. If that happens:

1. Inspect the error details to identify whether the limit is per minute, per day, or token-based.
2. Do not repeatedly rerun the script in a tight loop.
3. Wait for the relevant quota reset, use an account/model with available quota, or use the Ollama evaluation path.
4. Preserve the output CSV; the evaluator can resume by skipping successful rows and retrying failed ones.

The optional `EVAL_PAUSE_SECONDS` setting controls the evaluator's configured pause between requests. The shared `rate_limit.py` helper also applies its own pacing behavior. A delay is not a fix for daily quota exhaustion.

---

# Option 2 – Run with Ollama (local LLM)

## 1. Ollama setup

Install Ollama from the [official download page](https://ollama.com/download).

Download the judge model:

```bash
ollama pull llama3.2:3b
```

Confirm that the model is installed:

```bash
ollama list
```

Make sure the Ollama application/service is running. The default local API endpoint is:

```text
http://localhost:11434
```

You can verify the model interactively:

```bash
ollama run llama3.2:3b
```

Exit the interactive session after confirming it responds.

## 2. Configure Ollama

The Ollama evaluator uses these defaults:

- Model: `llama3.2:3b`
- Base URL: `http://localhost:11434`

You can override them in `.env`:

```env
EVAL_JUDGE_MODEL=llama3.2:3b
OLLAMA_BASE_URL=http://localhost:11434
```

No `GOOGLE_API_KEY` or Gemini quota is required for the Ollama path.

## 3. Run an Ollama pilot

```bash
QUALITY_OUTPUT_CSV=tool_selection_quality_ollama_results.csv EVAL_MAX_ROWS=5 python3 answer_quality_eval_ollama_fixed.py
```

## 4. Run the full Ollama evaluation

```bash
QUALITY_OUTPUT_CSV=tool_selection_quality_ollama_results.csv python3 answer_quality_eval_ollama_fixed.py
```

The evaluator checkpoints successful rows and resumes by skipping rows already marked `judge_status=success` in the selected output CSV. Failed rows can be retried on a later run.

### Ollama output

The output filename is:

```text
tool_selection_quality_ollama_results.csv
```

Ollama avoids hosted provider request quotas for local inference, but it is not unlimited compute. Runtime depends on available RAM/VRAM, CPU/GPU, model size, context length, and concurrent workload.

---

## Important: run commands from the experiment root

Run the commands from `04-answer-quality-evaluation`, where the Python scripts and input CSV are located.


Ollama:

```bash
QUALITY_OUTPUT_CSV=tool_selection_quality_ollama_results.csv python3 answer_quality_eval_ollama_fixed.py
```

Gemini:

```bash
QUALITY_OUTPUT_CSV=tool_selection_quality_gemini_results.csv python3 answer_quality_eval.py
```

The `QUALITY_OUTPUT_CSV` variable only specifies where the result file is written.

## Outputs and comparison

Use distinct output files for the two providers:

| Judge path | Script | Recommended output |
|---|---|---|
| Gemini | `answer_quality_eval.py` | `tool_selection_quality_gemini_results.csv` |
| Ollama | `answer_quality_eval_ollama_fixed.py` | `tool_selection_quality_ollama_results.csv` |

Each output contains per-answer scores, judge rationale, unsupported claims, strengths, suggested improvements, deterministic tool-selection assessment, and judge status.

Compare A vs B to understand whether the revised instructions improved answer quality while reducing unnecessary tool calls.

Compare B vs C to understand whether changing temperature added any answer-quality improvement beyond the revised instructions.

The scripts may produce different scores because the judge models are different. Do not assume that Gemini and Ollama will score every answer identically. When comparing providers, use the same input CSV, same evaluation rubric, and same set of rows. Review score differences manually.

If a script appends retry attempts, historical failed rows may remain in the output. For summary calculations, include only rows with:

```text
judge_status = success
```

Do not count failed attempts as zero scores. Preserve the original CSV as an execution history; create a separate clean analysis export if deduplication is required.

## Latest Ollama results

The latest Ollama result file contains 150 successful evaluations (50 per configuration) and 15 historical failed attempts. The reported metrics use only the 150 successful rows.

| Metric | A – Original, 0.7 | B – Revised, 0.7 | C – Revised, 0.0 |
|---|---:|---:|---:|
| Average answer quality | 4.62/5 | **4.66/5** | 4.63/5 |
| Factual accuracy (30 verifiable answers) | 4.93/5 | 4.90/5 | 4.93/5 |
| Tool-selection pass rate | 52% | **100%** | **100%** |
| Tool calls | 83 | 32 | 31 |
| Average agent latency | 11.45 s | 7.91 s | **6.82 s** |

Configuration B is the strongest overall balance in this dataset. Compared with A, it reduced tool calls by 61.4% and average agent latency by about 30.9%, while recording the highest average answer-quality score and a 100% expected tool-selection pass rate.

Configuration C recorded the lowest latency, but its average answer-quality score was slightly below B. This is an observed result for this test set, not proof that temperature 0.0 is universally better.

**Important:** the latency figures are from the original agent runs in Experiment 03. They are not the time taken by the Gemini or Ollama judge to score the answers.

## What is evaluated

### LLM judge (1–5)

- Factual accuracy, only when reference points are available.
- Relevance.
- Completeness.
- Clarity.

The composite score averages only applicable dimensions. Dynamic questions are not assigned a factual-accuracy score when the source dataset does not contain the raw tool observations needed to verify them.

### Deterministic tool-selection assessment

- `no_tool`: no tool expected.
- `calculator_optional`: no tool or calculator-only use is acceptable.
- Named tool: the expected tool must appear in the recorded calls.

The tool-selection pass rate is calculated from the `tool_selection_pass` field. It is separate from the LLM judge's answer-quality score.

## Important interpretation notes

- The agent model and judge model are independent. Changing the judge can change evaluation scores.
- Ollama avoids hosted API request quotas for local inference, but local compute, memory, disk, and concurrency remain finite.
- A local judge score is not automatically equivalent to a Gemini, GPT, or Claude judge score.
- LLM-as-a-judge is imperfect. Manually review a sample of scores and rationales.
- The source Experiment 03 CSV does not retain all raw weather/search/GitHub observations. Factual accuracy for those dynamic answers is therefore not scored.
- A `429` can indicate RPM, RPD, TPM, TPD, or another provider-specific quota. A fixed sleep can help with request pacing but cannot replenish an exhausted daily quota.

For the detailed experiment analysis, local LLM/provider discussion, Gemini quota experience, and explanations of RPM/RPD/TPM/TPD/ASH/ASD/ITPM/OTPM, see [`summary.md`](./summary.md).

## Official references

- [Groq – Rate Limits](https://console.groq.com/docs/rate-limits)
- [Ollama – Download](https://ollama.com/download)
- [Ollama – API documentation](https://docs.ollama.com/api)
- [Google Gemini – Rate limits and quotas](https://ai.google.dev/gemini-api/docs/rate-limits)
- [OpenAI – API rate limits](https://developers.openai.com/api/docs/guides/rate-limits)
- [Anthropic – API rate limits](https://platform.claude.com/docs/en/api/rate-limits)
