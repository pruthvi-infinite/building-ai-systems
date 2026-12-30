# Chapter 06 – Tool Calling: Comprehensive Summary

## 1. Chapter purpose

Chapter 06 explores how an LLM can request application-defined tools and how a Python application turns those requests into controlled operations. The chapter deliberately progresses beyond the first successful tool call: it adds multiple integrations, validation and error handling, execution control, and evaluation of both tool-selection behavior and answer quality.

**Core principle:** the model proposes an action; the host application validates, authorizes, executes, records, and controls it.

## 2. Starting point: the baseline implementation

The root `main.py` retains three local tools:

- `calculate()` – restricted arithmetic rather than unrestricted code execution.
- `get_weather()` – mock weather data for demonstrating tool calling without a live service.
- `search_knowledge()` – lookup against a small local sample knowledge source.

This baseline demonstrates the basic lifecycle:

1. Receive a user question.
2. Send the conversation and tool schemas to the model.
3. Receive an `AIMessage`, potentially containing structured `tool_calls`.
4. Resolve each requested name against the application's registered tools.
5. Execute the approved tool with validated arguments.
6. Append a `ToolMessage` correlated by the matching `tool_call_id`.
7. Invoke the model again so it can use the observation and answer or request another tool.

The model does not execute Python. `bind_tools()` makes schemas available to the model; it does not grant the model direct access to the application's runtime.

## 3. Tool ecosystem

The chapter grows from local tools to external integrations:

| Tool / integration | Purpose | Credential / dependency notes |
|---|---|---|
| Calculator | Programmatic arithmetic | Local; no external key |
| Mock weather | Demonstration data | Local; not current weather |
| Knowledge lookup | Local sample knowledge | Local; not a production RAG system |
| SerpApi Google search | Web search | `SERP_API_KEY` required for live use |
| Open-Meteo | Geocoding and live weather | Demonstrated public endpoints require no API key |
| Wikipedia | Article search and summary | Demonstrated public endpoints require no API key |
| GitHub | Repository and issue lookup | Public reads can work unauthenticated; `GITHUB_TOKEN` is optional and subject to GitHub limits |

A LangChain tool is the Python wrapper and schema exposed to the model. The external API, where present, is the remote service called by that wrapper.

## 4. Experiment progression

### Baseline – understand the tool-calling loop

The first implementation establishes the request/execute/return cycle and the distinction between model-generated requests and host-side execution.

### Experiment 01 – Register Multiple Local and External Tools

**Purpose:** expand the registry and expose multiple tools to the model.

**What was learned:**
- Tool names, descriptions, and typed arguments help the model select and call the right integration.
- A model response can contain more than one tool call.
- The host must process every call and return a corresponding `ToolMessage` with its original call ID.
- External integrations introduce configuration, network, authentication, provider availability, and quota failure modes.
- A tool wrapper should return a controlled result rather than exposing internal implementation details.

### Experiment 02 – Tool Validation and Failure Handling

**Purpose:** prevent malformed or unavailable requests from becoming uncontrolled execution failures.

**Controls added:**
- Explicit allow-list / registry lookup for tool names.
- Input and argument validation before invocation.
- Configuration checks for integrations whose credentials may be missing.
- Controlled exception and provider-error handling.
- Clear outcomes for unavailable tools and failures, reducing repeated attempts against an integration that cannot currently succeed.
- Automated tests for local behavior and error paths.

**What was learned:** model-generated tool names and arguments are untrusted. A model's request is not authorization. Tests should isolate local logic with mocked HTTP responses; live API tests are separate because they depend on credentials, network, quotas, and provider availability.

### Experiment 03 – Agent Execution Control

**Purpose:** control the complete execution lifecycle for one user request, not merely the behavior of an individual tool.

**Controls added:**
- `max_tool_rounds` – bounds the number of model responses that request tools.
- `max_total_tool_calls` – bounds the number of individual tool executions; necessary because one round can contain many calls.
- `max_execution_seconds` – cooperative wall-clock budget checked around execution. It cannot forcibly interrupt a synchronous request already blocked inside an API call.
- `call_signature()` – stable signature based on tool name and normalized arguments; JSON keys are sorted so equivalent argument dictionaries produce the same signature.
- Duplicate-call tracking – helps prevent repeated identical requests from causing loops.
- Pending tool-call closure – when execution stops, outstanding call IDs are closed with matching tool messages so the conversation remains structurally consistent.
- Partial-result preservation – observations collected before a limit or failure are retained.
- Graceful finalization – one final model invocation with tools disabled synthesizes the observations already collected and communicates uncertainty; it cannot restart tool execution.
- Metrics – rounds, individual calls, successful/failed/unavailable outcomes, elapsed time, finalization count, and termination reason.


**bogdagam taka example of execution-limit observation:**
The observed run had five tool-call rounds:
1. SerpApi search for `bogdagam taka 3 weather` – unavailable because its key was not configured.
2. Wikipedia search for `bogdagam taka` – no pages found.
3. SerpApi search for `bogdagam taka` – unavailable.
4. Open-Meteo lookup for `bogdagam taka` – no matching location.
5. Wikipedia search for `bogdagam taka` – unrelated results.

Gemini then requested another Google search, but the configured round limit stopped execution.
The hardcoded limit message ended the turn before Gemini could summarize partial findings or
answer the requested round-count question. This motivated graceful finalization.

**Important distinctions:**
- A *tool-call round* is one model response containing one or more tool requests.
- An *individual tool call* is one requested tool operation.
- A *model invocation* is one request to the LLM, including tool-selection and finalization calls.
- A *finalization invocation* is the single tool-free request after execution control stops further tool use.

A round limit alone is insufficient because one response can contain multiple calls. Duplicate detection is also not universal semantic duplicate detection: two identical calls may be legitimate in some workflows.

**Timeout limitation:** checking elapsed time before and after a synchronous call does not cancel an in-flight network request. Production systems need provider-level HTTP timeouts, cancellable async operations, or process isolation where hard cancellation is required.

### Experiment 03 – Tool-selection efficiency evaluation

**Purpose:** investigate whether the agent was calling tools for questions it could answer directly, and whether system instructions could improve tool selection.

The revised instructions established a clearer policy:
- Answer directly when the model can provide a reliable answer without external information.
- Do not call tools merely because they are available.
- Use tools for live information, external research, repository discovery, required knowledge lookup, or calculations where programmatic accuracy is valuable.
- Avoid repeated calls and disclose unavailable integrations or errors.

The controlled comparison used 10 questions, 5 repetitions per question, 3 configurations, and 50 runs per configuration (150 total):

| Configuration | Prompt | Temperature | Tool calls | No-tool runs | Average agent latency | Failed runs |
|---|---|---:|---:|---:|---:|---:|
| A | Original | 0.7 | 83 | 1/50 | 11.45 s | 0 |
| B | Revised | 0.7 | 32 | 25/50 | 7.91 s | 0 |
| C | Revised | 0.0 | 31 | 25/50 | 6.82 s | 0 |

**Observations:**
- A to B: tool calls fell by 61.4%; average agent latency fell by about 30.9%. Temperature stayed at 0.7, so this is the clearest comparison for the prompt change.
- A to C: tool calls fell by 62.7%; average latency fell by about 40.5%.
- B to C: tool calls fell from 32 to 31; the latency difference is an observation from this sample, not proof that lower temperature universally improves speed or quality.
- The original configuration called tools 32 times for general-knowledge questions and 20 times for conceptual questions. Both revised configurations made zero calls in those categories.
- Tool use remained present for calculation, live information, web research, and GitHub discovery. The revised prompt did not simply disable tools.

A separate earlier 60-run comparison used 30 runs per configuration and showed 51 versus 18 tool calls and average latency of 11.55 versus 6.93 seconds. It is a separate earlier run and must not be combined with the 150-run results.

**Interpretation:** clearer tool-selection instructions produced the largest measured efficiency improvement in the controlled comparison. Temperature changes had a smaller effect on tool-call count. These results describe the test dataset, not a universal performance guarantee.

### Experiment 04 – Answer-Quality Evaluation and LLM Provider Resilience

**Purpose:** verify that fewer tool calls did not come at the cost of answer quality, and separately assess whether expected tools were selected.

Experiment 04 evaluates the saved answers from Experiment 03. It does not rerun the agent or the external tools.

**Evaluation approach:**
- LLM judge dimensions: factual accuracy (only where reference points exist), relevance, completeness, and clarity.
- Deterministic tool-selection assessment: `no_tool`, `calculator_optional`, or a named expected tool.
- The judge's opinion and deterministic tool-selection check answer different questions. A correct answer can still involve unnecessary tool use; an appropriate tool call does not prove the returned data is correct.

**Why the judge moved to Ollama:** Gemini evaluation attempts repeatedly encountered `429 RESOURCE_EXHAUSTED` quota failures. Request pacing can reduce request bursts but cannot replenish an exhausted daily quota. The final evaluation used local Ollama with `llama3.2:3b` as the judge. The agent model/provider and judge model/runtime are independent components.

**Final results – 50 successfully judged answers per configuration:**

| Metric | A – Original, 0.7 | B – Revised, 0.7 | C – Revised, 0.0 |
|---|---:|---:|---:|
| Average answer quality | 4.62/5 | **4.66/5** | 4.63/5 |
| Factual accuracy (30 verifiable answers) | 4.93/5 | 4.90/5 | 4.93/5 |
| Tool-selection pass rate | 52% (26/50) | **100% (50/50)** | **100% (50/50)** |
| Agent tool calls | 83 | 32 | 31 |
| Average agent latency | 11.45 s | 7.91 s | **6.82 s** |

Factual accuracy is averaged only across the 30 questions per configuration with reference points. Dynamic questions are excluded because the source dataset did not retain the raw weather, web-search, or GitHub observations required to verify those answers.

**Interpretation:** B is the strongest overall balance in this dataset: it recorded the highest average answer-quality score, a 100% expected tool-selection pass rate, 61.4% fewer tool calls than A, and about 30.9% lower average agent latency. C was fastest, but its answer-quality score was slightly below B. This does not establish that 0.7 is always better than 0.0.

The final Ollama evaluation reports 150 successful evaluations. Historical failed attempts may remain in append-only result files; failed rows must not be counted as zero scores. Use only rows with `judge_status=success` for score calculations.

## 5. Provider limits and local evaluation learnings

Rate limits can apply to different dimensions. Common abbreviations include:

| Limit | Meaning |
|---|---|
| RPM / RPD | Requests per minute / day |
| TPM / TPD | Tokens per minute / day |
| ITPM / OTPM | Input tokens per minute / output tokens per minute |
| ASH / ASD | Audio seconds per hour / day (where supported) |

Provider-specific limit names and headers vary. A `429` response must be inspected to determine which limit was reached. A fixed sleep can reduce RPM/TPM burst pressure; it cannot restore exhausted RPD/TPD quota.

Ollama avoids hosted inference API request quotas for local inference, but it is not unlimited compute. RAM/VRAM, CPU/GPU, model size, context length, disk, concurrency, and throughput still constrain it. A local judge may score differently from Gemini, GPT, Claude, or another model. Keep the rubric and input consistent, manually inspect a sample, and compare judges where evaluation stakes justify it.

## 6. Cross-chapter technical learnings

### Tool calling vs agent

Tool calling is a model capability: the model can emit a structured tool request. An agent adds orchestration, state, repeated model/tool interaction, and a control policy around that capability.

### `bind_tools()` and `ToolMessage`

`bind_tools()` exposes schemas to the model. The host executes requests and returns each result with the matching `tool_call_id`. The model can then answer or request additional tools.

### LangChain StructuredTool

Tools decorated with LangChain's `@tool` are `StructuredTool` objects. Invoke them with `tool.invoke(args)` rather than assuming they are ordinary Python callables.

### Message content normalization

`AIMessage.content` may be a string or a list of content blocks. Normalize the content before display; do not index a string as if it were a list of dictionaries.

### Model vs host responsibilities

The model interprets the request, chooses tools, proposes arguments, interprets observations, and drafts an answer. The host binds tools, validates and authorizes requests, enforces limits, executes integrations, correlates messages, records metrics, and decides whether execution may continue.

## 7. What the experiments do not prove

- Fewer tool calls do not automatically mean better answers.
- A tool-selection pass rate does not prove factual correctness.
- An LLM-judge score is not a human ground truth and can vary by judge model and rubric.
- The dynamic-answer factuality gap remains because raw external observations were not captured in the evaluation input.
- The observed test results do not guarantee behavior on unseen prompts, other models, or other providers.
- Basic argument checks and an allow-list are not a complete production security boundary.
- A cooperative time budget does not forcibly cancel a blocked synchronous request.

## 8. Production considerations

A production implementation should additionally consider per-tool timeouts, cancellable async execution, classified retries with exponential backoff and jitter, idempotency keys for side effects, token/cost budgets, per-user quotas, concurrency limits, response-size limits, tracing, audit logs, authorization independent of the model, secret management, and human approval for consequential actions.

## 9. Final chapter takeaway

A reliable tool-using agent is not defined by how many tools it can access. It is defined by whether it selects tools appropriately, validates and authorizes every request, executes within explicit limits, handles failures without losing useful observations, communicates uncertainty, and measures both efficiency and answer quality.
