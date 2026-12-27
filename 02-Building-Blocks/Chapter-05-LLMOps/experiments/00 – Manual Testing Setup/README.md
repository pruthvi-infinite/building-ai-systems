# 00 – Manual Testing Setup

## 1. Objective

This experiment establishes the initial LangChain, Google Gemini, and LangSmith setup for prompt-injection testing.

The objective is to configure the environment, create a LangSmith dataset, add test examples, execute an initial evaluation, and verify that the dataset and experiment runs are visible in LangSmith.

This is the foundation for the subsequent prompt-injection experiments:

- Manual testing of vulnerable and hardened prompts.
- Deterministic security evaluation.
- LLM-as-a-Judge evaluation.

## 2. What This Experiment Introduces

By completing this setup, you will understand:

- How LangChain connects an application to Google Gemini.
- How LangSmith tracing and experiment tracking fit into an LLM application.
- The difference between a dataset, an example, a run, and an experiment.
- How to create a dataset and populate it with test examples.
- How to execute an evaluation against a dataset.
- How to inspect execution results in LangSmith.

## 3. High-Level Architecture

```text
                  Setup and Configuration
                           |
                           v
                 Configure Environment
                           |
                           v
                     dataset.py
                           |
                           v
                Create LangSmith Dataset
                           |
                           v
                  Add Test Examples
                           |
                           v
                       eval.py
                           |
                           v
                Execute Evaluation Runs
                           |
                           v
                 Results in LangSmith
```

Google Gemini performs model inference when the evaluation invokes the application. LangChain connects the application to Gemini. LangSmith stores and displays datasets, traces, experiment runs, and evaluation results; it does not host the Gemini model.

## 4. Folder Structure

```text
00-manual-testing-setup/
├── README.md
├── architecture.md
├── dataset.py
├── eval.py
├── prerequisites.md
└── requirements.txt
```

The two main scripts have separate responsibilities:

| File | Responsibility |
|---|---|
| `dataset.py` | Creates or retrieves the LangSmith dataset and adds the test examples. |
| `eval.py` | Loads the dataset and executes the configured evaluation workflow. |
| `architecture.md` | Describes the setup and execution architecture. |
| `prerequisites.md` | Records setup requirements and environment preparation. |
| `requirements.txt` | Lists the Python dependencies. |

## 5. Prerequisites

Complete the repository's root `prerequisites.md` first.

You need:

- Python 3.10 or later.
- A Google AI Studio API key with access to the configured Gemini model.
- A LangSmith account and API key.
- A LangSmith workspace in which you can create datasets and experiments.
- The required Python packages listed in `requirements.txt`.

## 6. Environment Setup

Open a terminal in the `00-manual-testing-setup` directory.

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

### Step 3 – Configure environment variables

Create a `.env` file in this experiment directory and populate the variables required by the scripts.

Example:

```env
GOOGLE_API_KEY=your_google_ai_studio_api_key
GEMINI_MODEL=your_supported_gemini_model

LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=your_langsmith_project_name
LANGSMITH_ENDPOINT=your_langsmith_api_endpoint
```

Use the exact variable names read by the Python scripts. If the scripts use a different naming convention, keep the code and `.env` file consistent.

Do not hardcode project names or API keys in Python source files. Keep credentials in `.env`, and ensure `.env` is included in `.gitignore`. Commit an `.env.example` containing placeholder values if you want to document the required configuration.

### Select the correct LangSmith endpoint

The LangSmith API endpoint must match the hosting region of your workspace. Check your workspace's current LangSmith documentation or settings and configure the corresponding API endpoint.

Examples of commonly used dashboard/API endpoint pairs:

| LangSmith dashboard URL | Hosting region | API endpoint |
|---|---|---|
| `https://aws.smith.langchain.com` | AWS US | `https://aws.api.smith.langchain.com` |
| `https://smith.langchain.com` | GCP US | `https://api.smith.langchain.com` |
| `https://apac.smith.langchain.com` | GCP APAC | `https://apac.api.smith.langchain.com` |
| `https://eu.smith.langchain.com` | GCP EU | `https://eu.api.smith.langchain.com` |
| `https://azure.smith.langchain.com` | Azure US | `https://azure.api.smith.langchain.com` |

These mappings are a setup reference, not a permanent guarantee. Confirm the endpoint for your workspace before running the scripts.

## 7. Create the LangSmith Dataset

Run the dataset script:

```bash
python dataset.py
```

The script is responsible for creating or retrieving the configured LangSmith dataset and adding the test examples.

After it completes, open LangSmith and verify:

- The expected dataset exists.
- The dataset contains the expected examples.
- The input fields and any reference/output fields have the expected structure.
- The script has not unintentionally created duplicate datasets or examples.

If the script is designed to reuse an existing dataset, verify that it is adding or updating examples as intended.

## 8. Execute the Evaluation

After the dataset is available, run:

```bash
python eval.py
```

The evaluation script should load the configured dataset, execute the target application or evaluation function for its examples, and record the experiment results in LangSmith.

The exact evaluator and scoring behavior depend on the implementation in `eval.py`. This initial setup is primarily intended to verify that the dataset-to-experiment workflow is functioning.

## 9. Verify the Results in LangSmith

Open the LangSmith workspace and check the following:

1. Navigate to the Datasets section and open the dataset created by `dataset.py`.
2. Confirm that the expected test examples are present.
3. Navigate to the relevant project or experiment view.
4. Locate the experiment created by `eval.py`.
5. Open individual runs and inspect their inputs, outputs, status, latency, and available evaluation feedback.
6. Investigate any failed runs or missing results.

Keep the dataset name and experiment/project names consistent with the values configured in the scripts and environment.

## 10. Understanding the LangSmith Building Blocks

| Term | Meaning |
|---|---|
| Dataset | A collection of evaluation examples used to test an application. |
| Example | An individual test record containing the input and, where applicable, a reference output or expected information. |
| Run | A recorded execution of the application or a component during evaluation. |
| Experiment | A collection of runs produced by evaluating a particular application or configuration against a dataset. |
| Evaluator | Logic that assesses a run and produces a score, label, or feedback. |

Tracing and evaluation are related but different. Tracing helps inspect what happened during execution. Evaluation assesses how well the application performed against defined criteria.

## 11. Troubleshooting

| Issue | What to check |
|---|---|
| `GOOGLE_API_KEY` missing | Confirm that `.env` exists in the expected directory and the variable name matches the code. |
| LangSmith authentication error | Check the API key, workspace access, and endpoint. |
| No traces or experiment results | Confirm tracing configuration, project name, dataset name, and successful script execution. |
| Dataset not found | Run `dataset.py` and verify the dataset name used by both scripts. |
| Duplicate datasets or examples | Check whether the script reuses an existing dataset or always creates a new one. |
| Gemini authentication error | Verify the Google API key and model access. |
| Quota or rate-limit error | Check the provider's current quota and request limits. |
| Model identifier error | Verify that the configured model is available to your account and supported by the installed integration. |
| Module not found | Activate the virtual environment and install `requirements.txt`. |
| No experiment appears | Inspect the terminal output and LangSmith workspace/project selection; confirm that `eval.py` completed successfully. |

## 12. Security and Privacy

- Never commit `.env` or API keys.
- Do not hardcode credentials in source code.
- Use synthetic or non-sensitive test data.
- Remember that traces can contain prompts, model responses, inputs, outputs, and metadata.
- Review workspace permissions and data-handling settings before tracing real application data.
- Keep `.venv`, caches, and temporary execution files out of Git.

## 13. Expected Outcome

At the end of this setup:

1. The Python environment is configured.
2. The application can access the configured Gemini and LangSmith services, where required by the scripts.
3. The LangSmith dataset is created or retrieved.
4. The expected test examples are available.
5. `eval.py` can execute the evaluation workflow.
6. The resulting experiment and runs can be inspected in LangSmith.

## 14. How This Leads to the Next Experiments

This setup is the starting point for the following stages:

| Experiment | Focus |
|---|---|
| `01-prompt-injection-manual-testing` | Manually compare vulnerable and hardened prompts using prompt-injection test cases. |
| `02-prompt-injection-evaluation` | Introduce repeatable, deterministic security checks. |
| `03-llm-as-a-judge` | Use an LLM judge to assess semantic security behavior. |

**Learning takeaway:** First establish that datasets and experiments can be created and inspected. Then use that foundation to test prompt behavior, automate security evaluation, and introduce semantic evaluation.
