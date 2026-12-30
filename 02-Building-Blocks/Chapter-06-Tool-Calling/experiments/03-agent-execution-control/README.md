# Experiment 03 – Agent Execution Control

## Objective

Experiment 01 taught the application to register tools and execute model-requested calls. Experiment 02 strengthened the boundary around each individual call through input validation and controlled error handling. Experiment 03 controls the complete lifecycle of one user turn.

The goal is to make the agent stop predictably, avoid wasteful repeated calls, preserve useful observations, and produce a grounded final answer when an execution budget is reached.

## What this experiment adds

- Maximum tool-call rounds.
- Maximum individual tool invocations across the turn.
- A wall-clock execution deadline checked before and after synchronous calls.
- Detection and blocking of repeated identical tool requests within one turn.
- Tool messages for calls that were not executed after a limit was reached, preserving valid tool-call history.
- One final model invocation without tools when execution stops because of a control limit.
- Per-turn metrics and an explicit termination reason.

## Architecture

```text
User request
    |
    v
Gemini with registered tool schemas
    |
    v
Tool-call round
    |
    +--> Check round budget
    +--> Check total-call budget
    +--> Check elapsed-time budget
    +--> Check repeated-call signature
    |
    v
Experiment 02 validation + registered tool invocation
    |
    v
ToolMessage observations
    |
    +--> Continue if budgets allow
    |
    +--> Stop if a budget is reached
              |
              v
       Close pending tool calls with ToolMessages
              |
              v
       One tool-free finalization call
              |
              v
       Final answer + execution metrics
```

## Controls

Defaults are defined at the top of `main.py`:

```python
MAX_TOOL_ROUNDS = 5
MAX_TOTAL_TOOL_CALLS = 10
MAX_EXECUTION_SECONDS = 60
MAX_FINALIZATION_CALLS = 1
MAX_IDENTICAL_CALLS = 1
```

These are experiment defaults, not universal production values. Tune them based on provider latency, API quotas, workload, and user experience.

### Important definitions

- **Tool-call round:** one model response containing one or more tool calls.
- **Individual tool call:** one invocation of one registered tool.
- **Model invocation:** one request to Gemini. This includes tool-selection turns and the final tool-free call.
- **Finalization call:** one model invocation after execution has stopped, asking for an answer from already collected observations.

For example, if Gemini requests weather for four cities and a calculation in one response, that is one tool-call round and five individual tool calls.

## Repeated-call protection

The application creates a stable signature from the tool name and normalized JSON arguments. The default allows one execution of an identical signature in a user turn. A later identical request is answered with a synthetic `ToolMessage` explaining that the repeated call was blocked.

This is deliberately conservative. In a production system, a repeated call may sometimes be legitimate after state changes. More advanced implementations should consider the previous result, error class, idempotency, tool side effects, and whether the arguments have materially changed.

The counter is per user turn; a new user question starts a new execution context.

## Graceful finalization and message history

When a model response contains tool calls, every call needs a corresponding tool result in the conversation history. If a budget is reached partway through a batch, the application appends a `ToolMessage` for each unexecuted call before finalization. This avoids leaving the assistant's tool-call message with unresolved call IDs.

The finalization call uses the unbound base model, not the tool-bound model. It is instructed not to request tools and to answer only from the observations already present. It must disclose missing evidence rather than inventing a result.

## Metrics

`answer_question()` returns a dictionary:

```python
{
    "answer": "...",
    "metrics": {
        "tool_rounds": 1,
        "total_tool_calls": 3,
        "successful_calls": 2,
        "failed_calls": 1,
        "unavailable_calls": 0,
        "finalization_calls": 1,
        "elapsed_seconds": 4.25,
        "termination_reason": "tool_round_limit"
    }
}
```

The numbers above are illustrative, not a promised run result.

Termination reasons include:

- `model_completed`
- `tool_round_limit`
- `total_tool_call_limit`
- `execution_time_limit`
- `model_invocation_error`

## Important timeout limitation

The loop is synchronous. It checks the elapsed-time budget before and after `model.invoke()` and tool execution, but it cannot forcibly interrupt a request already blocked inside a synchronous HTTP call. Configure provider-level request timeouts as well. Hard cancellation requires an execution model that supports cancellable asynchronous operations or isolated worker processes.

## Setup and run

This experiment reuses the chapter-level `tools/` package. Keep the shared tools in:

```text
Chapter-06-Tool-Calling/tools/
```

The expected layout is:

```text
Chapter-06-Tool-Calling/
├── .env
├── .env.example
├── requirements.txt
├── tools/
│   ├── __init__.py
│   └── ...
└── experiments/
    └── 03-agent-execution-control/
        ├── main.py
        ├── README.md
        ├── SUMMARY.md
        └── tests/
            └── test_execution_control.py
```

Run from the Chapter 06 directory:

```bash
python -m pip install -r requirements.txt
python experiments/03-agent-execution-control/main.py
```

Run the tests from the Chapter 06 directory:

```bash
python -m pytest experiments/03-agent-execution-control/tests -q
```

If your Chapter 06 shared `tools/` directory is currently located only inside Experiment 02, move the canonical shared tools package to the Chapter 06 root or adjust `CHAPTER_ROOT` and imports consistently. Do not keep two divergent copies of the shared tools.

## Suggested manual scenarios

1. **Several calls in one round:** Ask for weather for multiple supported cities and a calculation. Inspect rounds versus total calls.
2. **Multi-round task:** Ask a question that reasonably requires a search followed by a summary. Observe the round count.
3. **Round limit:** Temporarily set `MAX_TOOL_ROUNDS = 1` and request a multi-step task.
4. **Total-call limit:** Set `MAX_TOTAL_TOOL_CALLS = 2` and request three or more independent tool operations in one question.
5. **Repeated call:** Use a mocked model in the unit tests to request the same tool with identical arguments more than once.
6. **Unavailable integration:** Remove the SerpApi key and ask for web search. Confirm that the agent does not repeatedly request the unavailable tool.
7. **Unresolved village:** Ask for weather for a small locality such as Bogdagam Taka. Confirm that it asks for a nearby town/district instead of fabricating coordinates.
8. **Partial result:** Force a limit after one successful tool result and verify that finalization uses that result while disclosing what remains unknown.
9. **Time budget:** Set a very small time budget in a mocked test and verify the correct termination reason.

## Validation

The unit tests use fake models and monkeypatched tool registries. They do not call Gemini or external APIs. This makes the control-flow tests deterministic and avoids consuming provider quotas.

Run:

```bash
python -m pytest experiments/03-agent-execution-control/tests -v
```

## Scope and next steps

This experiment provides basic execution controls, not a production agent runtime. Further hardening could include provider-native timeouts, cancellation, retries with exponential backoff and jitter, idempotency keys for side-effecting tools, per-tool budgets, token budgets, concurrency controls, audit logs, authorization policies, and human approval for consequential actions.
