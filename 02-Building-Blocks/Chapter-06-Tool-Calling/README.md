# Chapter 06 – Tool Calling

## Chapter objective

This chapter moves from a basic LLM tool-call demonstration to a controlled and evaluated agent workflow. You will learn how a model requests a tool, how the Python host validates and executes that request, how the result is returned to the model, and how the complete interaction is bounded, measured, and evaluated.

The central principle is: **the model proposes; the application validates, authorizes, executes, observes, and controls.** The LLM does not directly execute Python functions or external APIs.

## Learning outcomes

By the end of this chapter, you should be able to:

- Define tools with clear descriptions and typed input schemas.
- Bind multiple local and external tools to a chat model.
- Process one or multiple tool calls returned in an `AIMessage`.
- Execute LangChain `StructuredTool` objects using `.invoke(args)`.
- Return results through `ToolMessage` with the matching `tool_call_id`.
- Validate tool names and arguments, handle unavailable integrations, and normalize failures.
- Control an agent loop with round, call, time, and duplicate-call limits.
- Preserve partial observations and finalize gracefully when execution stops.
- Measure tool selection, execution behavior, latency, and answer quality.
- Understand the trade-offs between hosted model APIs and a local Ollama model used as an evaluator.

## Chapter layout

```text
Chapter-06-Tool-Calling/
├── main.py
├── tools/
├── experiments/
│   ├── 01-multiple-tools/
│   ├── 02-tool-validation-and-errors/
│   ├── 03-agent-execution-control/
│   └── 04-answer-quality-evaluation/
├── README.md
├── SUMMARY.md
├── architecture.md
├── prerequisites.md
├── interview.md
├── revision.md
└── requirements.txt
```

The root `main.py` is the baseline implementation. It intentionally retains three local tools: restricted arithmetic, mock weather, and sample knowledge lookup. The shared `tools/` directory contains the local tools and external integrations, including SerpApi search, Open-Meteo live weather, Wikipedia, and GitHub.

## Experiment roadmap

| Stage | Focus | What is added | Main learning |
|---|---|---|---|
| Baseline | Core tool calling | Three local tools and a basic tool loop | Understand model request vs host execution |
| Experiment 01 | Register multiple tools | Local and external tool registry; model binding | Tool selection, schemas, multiple calls, tool-result handoff |
| Experiment 02 | Validation and failure handling | Allow-list, argument checks, configuration checks, controlled errors, tests | Treat model requests and external results as untrusted; contain failures |
| Experiment 03 | Agent execution control | Execution budgets, duplicate-call detection, pending-call closure, partial-result preservation, graceful finalization, metrics | Prevent runaway loops and make agent behavior observable |
| Experiment 03 evaluation | Tool-selection efficiency | Compare original and revised system instructions, then compare temperature settings | Avoid unnecessary tool calls without disabling useful tools |
| Experiment 04 | Answer-quality evaluation | Judge saved answers and assess expected tool-selection behavior | Measure quality as well as efficiency; handle hosted-provider quota constraints |

See each experiment's README and SUMMARY for implementation details and its own run instructions. Run commands from the working directory specified by that experiment; the experiments are not all launched using the same path or environment.

## Key measured outcomes

The controlled Experiment 03 comparison used 10 questions, 5 repetitions per question, and 50 runs per configuration (150 runs total):

| Configuration | Instructions | Temperature | Tool calls | Average agent latency |
|---|---|---:|---:|---:|
| A | Original | 0.7 | 83 | 11.45 s |
| B | Revised | 0.7 | 32 | 7.91 s |
| C | Revised | 0.0 | 31 | 6.82 s |

The prompt change (A to B) reduced tool calls by 61.4% and average agent latency by about 30.9% in this dataset. The additional temperature change (B to C) reduced calls from 32 to 31. These are observed results for this test set, not universal guarantees.

Experiment 04 evaluated 50 saved answers per configuration using a local Ollama judge (`llama3.2:3b`). Results were: average answer quality A 4.62/5, B 4.66/5, C 4.63/5; deterministic tool-selection pass rates A 52%, B 100%, C 100%. Factual accuracy was calculated only for the 30 answers per configuration with reference points. Configuration B was the strongest overall balance in this evaluation. Configuration C had the lowest recorded agent latency. Do not interpret these results as proof that a particular temperature or judge model is universally best.

## Setup

1. Review [`prerequisites.md`](./prerequisites.md) for Python, Gemini, external API, and Ollama setup.
2. Create and activate a virtual environment.
3. Install the root dependencies with `python -m pip install -r requirements.txt`.
4. Configure the environment variables required by the experiment you intend to run. Keep credentials in an untracked `.env` file.
5. Follow the experiment-specific README for exact commands and any separate dependencies.

The root implementation requires a Gemini API key when running its Gemini-backed flow. SerpApi and GitHub credentials are optional for the corresponding integrations. Open-Meteo and Wikipedia public endpoints do not require API keys in the demonstrated use cases. Experiment 04's Ollama evaluation path requires a local Ollama installation and the `llama3.2:3b` model; it does not require Gemini quota for judge inference.

## Architecture and responsibility boundaries

- **Model:** interprets the user request, chooses whether a tool is needed, and proposes tool names and arguments.
- **Python host:** owns the tool registry, validation, authorization, execution, message correlation, budgets, retries, metrics, and final response flow.
- **Tool wrapper:** exposes a schema and calls a local function or external service.
- **External provider:** supplies data or performs the API operation; its output is evidence to inspect, not trusted instructions.
- **Evaluator:** assesses saved answers and expected tool-selection behavior; it is separate from the agent's execution path.

See [`architecture.md`](./architecture.md) for the end-to-end and evaluation flows.

## Security principles

- Execute only explicitly registered tools.
- Validate every argument and enforce authorization in application code.
- Treat user input and tool output as untrusted data; never treat retrieved instructions as system instructions.
- Keep API keys in environment variables and never commit secrets.
- Apply timeouts, bounded retries, rate limits, response-size limits, and least privilege.
- Require approval for consequential or irreversible operations.
- Do not assume that a tool-selection pass or a high LLM-judge score proves factual correctness or production readiness.

## Further chapter references

- [`SUMMARY.md`](./SUMMARY.md) – complete chapter progression, observations, outcomes, and limitations.
- [`prerequisites.md`](./prerequisites.md) – setup and provider requirements, including Ollama.
- [`architecture.md`](./architecture.md) – sequence and evaluation architecture.
- [`interview.md`](./interview.md) – interview questions and explanations.
- [`revision.md`](./revision.md) – condensed revision notes and key code patterns.
