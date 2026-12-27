# Chapter 05 – LLMOps with LangChain, Google Gemini, and LangSmith

## 1. Objective

Build a Gemini-powered LangChain application and use LangSmith to trace and inspect its execution.

In this chapter, you will learn:
- LLMOps fundamentals
- LangSmith setup and integration
- Tracing and run inspection
- Inputs, outputs, latency, and errors
- The difference between tracing and evaluation
- Foundations for datasets and experiments

## 2. Architecture

```text
                    User question
                         |
                         v
                ChatPromptTemplate
                         |
                         v
              ChatGoogleGenerativeAI
                   (Google Gemini)
                         |
                         v
                  StrOutputParser
                         |
                         v
                   Final response

       LangSmith observes the LangChain execution
       when tracing is enabled in the environment.
```

Google Gemini performs model inference. LangChain connects the application to Gemini. LangSmith observes and evaluates application execution; it does not host the Gemini model.

## 3. Folder structure

```text
05-llmops/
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

## 4. Prerequisites

Complete the repository's root `prerequisites.md` first. You need:
- Python 3.10+
- Google Gemini API key
- LangSmith account and API key
- A LangSmith tracing project (or permission to create one on first trace)

If the `05-llmops` folder does not exist in your local repository, create it at the repository root before adding these chapter files. The chapter folder must contain `code.py`, `requirements.txt`, `.env.example`, and the Markdown learning files shown above.

## 5. Setup

Open a terminal in the `05-llmops` directory.

### Step 1 – Create a virtual environment

**Windows PowerShell**
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 2 – Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 3 – Configure `.env`

Copy `.env.example` to `.env`.

**Windows PowerShell**
```powershell
Copy-Item .env.example .env
```

**macOS/Linux**
```bash
cp .env.example .env
```

Populate the values:

```env
GOOGLE_API_KEY=your_google_ai_studio_api_key
GEMINI_MODEL=gemini-2.5-flash

LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=your_langsmith_project_name
```

`LANGSMITH_PROJECT` is read from the environment. The project name is not hardcoded in `code.py`.

### Select the correct LangSmith endpoint

The LangSmith API endpoint must match the hosting region of your LangSmith workspace. Add the matching endpoint to `.env` as `LANGSMITH_ENDPOINT`.

| LangSmith dashboard URL | Region / hosting | `LANGSMITH_ENDPOINT` |
|---|---|---|
| `https://aws.smith.langchain.com` | AWS US | `https://aws.api.smith.langchain.com` |
| `https://smith.langchain.com` | GCP US | `https://api.smith.langchain.com` |
| `https://apac.smith.langchain.com` | GCP APAC | `https://apac.api.smith.langchain.com` |
| `https://eu.smith.langchain.com` | GCP EU | `https://eu.api.smith.langchain.com` |
| `https://azure.smith.langchain.com` | Azure US | `https://azure.api.smith.langchain.com` |

**Important:** These dashboard-to-API endpoint mappings are environment-specific and may change over time. Treat this table as a setup reference, not a permanent guarantee. Before configuring the application, check the current LangSmith documentation and the endpoint shown for your workspace/region. Use the API endpoint corresponding to the dashboard where your workspace is hosted; do not assume every account uses the default US GCP endpoint.


### Step 4 – Run the application

```bash
python main.py
```

Enter a question. Type `exit` or `quit` to stop.

## 6. Verify LangSmith tracing

1. Run the application.
2. Submit one or more non-sensitive questions.
3. Open LangSmith.
4. Open the project whose name is configured in `LANGSMITH_PROJECT`.
5. Inspect the trace and its inputs, outputs, run hierarchy, latency, and status.

If the project is missing, verify the project name and workspace permissions. Depending on the workspace configuration, the first trace may create the project automatically.

## 7. Troubleshooting

| Issue | What to check |
|---|---|
| `GOOGLE_API_KEY` missing | `.env` exists in this chapter folder and the variable is spelled correctly |
| No traces in LangSmith | `LANGSMITH_TRACING=true`, valid API key, project name, network access |
| Gemini authentication error | Google AI Studio key and model access |
| Quota or rate-limit error | Current Google quota and billing/account settings |
| Model identifier error | Model identifier supported by your account and installed integration |
| Module not found | Virtual environment is active and `pip install -r requirements.txt` completed |

## 8. Security and privacy

- Never commit `.env`.
- Never paste API keys into source code or prompts.
- Traces may contain prompt text, model responses, and metadata.
- Use synthetic or non-sensitive data for this learning chapter.
- Review workspace access and data-handling settings before tracing real applications.


## Practical experiments

The `experiments/` directory contains three progressive exercises:

1. `01-prompt-injection-manual-testing/` — compare vulnerable and hardened prompts manually.
2. `02-prompt-injection-evaluation/` — create a LangSmith dataset and run deterministic evaluations.
3. `03-llm-as-a-judge/` — add semantic evaluation with a Gemini-based judge and repeated runs.

Start with [the experiments guide](experiments/README.md). All experiments reuse the Chapter 05 virtual environment, `.env`, and `requirements.txt`.
