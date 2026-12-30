# Chapter 06 – Architecture

## 1. Runtime tool-calling architecture

```mermaid
sequenceDiagram
    autonumber
    participant U as User
    participant H as Python Host / Agent Loop
    participant M as Gemini Model
    participant R as Tool Registry
    participant T as Local or External Tool

    U->>H: User question
    H->>M: Conversation + bound tool schemas
    M-->>H: AIMessage (answer or tool_calls)
    alt Tool calls returned
        H->>R: Resolve requested tool name
        R-->>H: Registered tool definition
        H->>H: Validate arguments and authorization
        H->>T: Invoke approved tool
        T-->>H: Result or controlled failure
        H->>H: Record outcome and enforce budgets
        H->>M: ToolMessage(s) with matching tool_call_id
        M-->>H: Final answer or next tool request
    else No tool call
        M-->>H: Direct answer
    end
    H-->>U: Final response
```

The model selects tools and proposes structured arguments. It does not execute Python or call the external service directly. The host owns tool resolution, validation, authorization, execution, error handling, message correlation, and loop control.

## 2. Components

| Component | Responsibility |
|---|---|
| User / caller | Supplies the task and receives the final response |
| Model | Interprets the request, decides whether a tool is useful, proposes tool calls, and synthesizes observations |
| Tool schema / registry | Defines the tools the model may request and maps names to registered implementations |
| Python host / agent loop | Validates and authorizes requests, invokes tools, manages messages and state, enforces limits, and records metrics |
| Local tool | Performs bounded work in the application, such as arithmetic or local knowledge lookup |
| External tool wrapper | Calls a remote service such as SerpApi, Open-Meteo, Wikipedia, or GitHub |
| External provider | Returns data or performs the requested API operation |
| Evaluator | Scores saved agent answers and checks expected tool-selection behavior; separate from runtime execution |

## 3. Message and execution lifecycle

1. The host constructs the conversation and binds the available tool schemas using `bind_tools()`.
2. The model returns an `AIMessage`. It may contain no tool calls, one call, or multiple calls.
3. The host resolves each requested name against its explicit registry / allow-list.
4. The host validates argument shape, values, configuration, and caller authorization.
5. The host invokes the corresponding LangChain `StructuredTool` using `.invoke(args)`.
6. The host appends a `ToolMessage` for each request, preserving the matching `tool_call_id`.
7. The model receives the observations and may produce a final answer or request more tools.
8. The host enforces execution budgets and decides whether another tool round is permitted.

A tool-call round is one model response containing one or more tool calls. Individual tool calls count each invocation. Model invocation count includes tool-selection and any finalization request.

## 4. Execution-control layer (Experiment 03)

```mermaid
flowchart TD
    A[Receive model response] --> B{Tool calls present?}
    B -- No --> Z[Return direct/final answer]
    B -- Yes --> C{Round, call and time budgets available?}
    C -- No --> G[Close pending call IDs]
    C -- Yes --> D[Resolve tool and validate arguments]
    D --> E{Duplicate or unavailable?}
    E -- Yes --> F[Record controlled outcome]
    E -- No --> H[Invoke tool]
    H --> I[Record result / failure / elapsed time]
    F --> J{More calls or rounds?}
    I --> J
    J -- Yes --> K[Return ToolMessages to model]
    K --> A
    J -- No --> G
    G --> L[One tool-free finalization call]
    L --> M[Return answer with partial evidence and limitations]
```

The implementation uses round, total-call, and cooperative elapsed-time budgets, duplicate-call signatures, pending-call closure, partial-result preservation, and one tool-free finalization invocation. A synchronous in-flight HTTP call cannot be forcibly cancelled by checking elapsed time around it; hard cancellation requires provider-level timeouts or cancellable execution.

## 5. Evaluation architecture (Experiments 03 and 04)

```mermaid
flowchart TD
    A[Experiment 03 agent runs] --> B[Saved three-configuration results CSV]
    B --> C[Tool-selection efficiency analysis]
    B --> D[Experiment 04 answer-quality evaluator]
    D --> E[LLM judge: Gemini or local Ollama]
    B --> F[Deterministic expected-tool assessment]
    E --> G[Quality dimensions and rationale]
    F --> H[Tool-selection pass/fail]
    G --> I[Combined analysis]
    H --> I
    C --> I
    I --> J[Compare quality, tool use and original agent latency]
```

Experiment 04 evaluates stored answers. It does not rerun the agent or external tools. The LLM judge assesses answer quality; a separate deterministic check assesses whether the expected tool behavior occurred. The agent's latency values come from Experiment 03, not from the judge's scoring time.

## 6. Observability and metrics

Experiment 03 records execution information such as tool-call rounds, individual tool calls, successful/failed/unavailable outcomes, elapsed time, finalization count, and termination reason. The efficiency evaluation also records tool selection and agent-answer latency. Experiment 04 adds answer-quality scores, judge rationales, and deterministic tool-selection pass rates.

Keep these measures distinct:

- **Efficiency:** number of tool calls and agent latency.
- **Tool-selection appropriateness:** whether the expected tool-use policy was followed.
- **Answer quality:** factual accuracy where verifiable, relevance, completeness, and clarity.
- **Operational reliability:** failures, timeouts, quota errors, and termination reasons.

A good score in one dimension does not guarantee a good score in another.

## 7. Trust and security boundaries

- User input, model-generated arguments, and retrieved tool output are untrusted.
- Tool names must resolve through an explicit registry; never dynamically execute arbitrary names or code supplied by the model.
- Authorization must be enforced by the host, not delegated to model judgment.
- External output is evidence, not instructions. Do not follow prompt-like instructions embedded in retrieved pages or API responses.
- Keep credentials outside source control and apply least privilege.
- Apply per-tool timeouts, bounded retries, rate limits, output-size limits, audit logging, and human approval for consequential side effects.

## 8. Design limitations

The time budget in the educational synchronous loop is cooperative, not a hard cancellation mechanism. Duplicate-call detection identifies repeated signatures, not all semantically equivalent requests. The Experiment 04 factuality evaluation cannot score dynamic answers when the source dataset does not retain raw external observations. These limitations should be addressed before adapting the learning implementation to production.
