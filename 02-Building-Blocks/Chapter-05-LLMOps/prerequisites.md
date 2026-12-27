# Prerequisites – Building AI Systems

This file contains the common setup and the additional requirements for Chapter 05.

## 1. General requirements

- Python 3.10 or newer
- Git
- A code editor such as Visual Studio Code
- Internet connectivity for package installation and Gemini/LangSmith API access

Check Python:

```bash
python --version
```

On some macOS/Linux systems:

```bash
python3 --version
```

## 2. Create and activate a virtual environment

Run these commands from the chapter folder (`05-llmops`).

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

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

## 3. Google Gemini setup

1. Open [Google AI Studio](https://aistudio.google.com/apikey).
2. Sign in with your Google account.
3. Create an API key.
4. Store it in the chapter's `.env` file as `GOOGLE_API_KEY`.
5. Do not commit the key to Git.

Google API availability, model access, quotas, and pricing depend on Google's current policies and account eligibility.

## 4. LangSmith setup

1. Open [LangSmith](https://smith.langchain.com/) and sign in or create an account.
2. Open **Settings** and locate **API Keys**.
3. Create a new API key and copy it securely.
4. In the LangSmith workspace, open **Tracing Projects**.
5. Create a project for this chapter, for example `chapter-05-llmops-gemini`.
6. Add the API key and project name to the chapter's `.env` file:
   - `LANGSMITH_TRACING=true`
   - `LANGSMITH_API_KEY=your_langsmith_api_key`
   - `LANGSMITH_PROJECT=your_project_name`

The project name must be supplied through the environment variable. Do not hardcode it in Python code. If the project is not present, LangSmith can create it when the first trace is submitted, subject to workspace permissions and configuration.

### Choose the endpoint for your workspace

The browser dashboard URL and API endpoint are different. Set `LANGSMITH_ENDPOINT` to the API endpoint matching your workspace's hosting region.

| LangSmith dashboard URL | Region / hosting | `LANGSMITH_ENDPOINT` |
|---|---|---|
| `https://aws.smith.langchain.com` | AWS US | `https://aws.api.smith.langchain.com` |
| `https://smith.langchain.com` | GCP US | `https://api.smith.langchain.com` |
| `https://apac.smith.langchain.com` | GCP APAC | `https://apac.api.smith.langchain.com` |
| `https://eu.smith.langchain.com` | GCP EU | `https://eu.api.smith.langchain.com` |
| `https://azure.smith.langchain.com` | Azure US | `https://azure.api.smith.langchain.com` |

**Important:** These dashboard-to-API endpoint mappings are environment-specific and may change over time. Treat this table as a setup reference, not a permanent guarantee. Before configuring the application, check the current LangSmith documentation and the endpoint shown for your workspace/region. Use the API endpoint corresponding to the dashboard where your workspace is hosted; do not assume every account uses the default US GCP endpoint.


**Privacy:** LangSmith traces may contain prompts, inputs, outputs, and metadata. Use non-sensitive learning examples. Never put API keys, passwords, personal data, or production secrets in prompts.

## 5. Install chapter dependencies

From the `05-llmops` folder, activate the virtual environment and run:

```bash
pip install -r requirements.txt
```

## 6. Environment file

Copy `.env.example` to `.env` in the `05-llmops` folder and populate the values:

```env
GOOGLE_API_KEY=your_google_ai_studio_api_key
GEMINI_MODEL=gemini-2.5-flash

LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=your_langsmith_project_name
```

Keep `.env` private. The chapter `.gitignore` excludes it and allows `.env.example` to remain tracked.


## Chapter 05 experiments

The three Chapter 05 experiments share the Chapter 05 virtual environment and dependencies. From the `05-llmops` directory, install with `pip install -r requirements.txt`, configure `.env` from `.env.example`, then follow `experiments/README.md`. The LLM-as-a-Judge exercise makes additional Gemini calls; set `EVAL_REPETITIONS=1` for a low-cost initial run.
