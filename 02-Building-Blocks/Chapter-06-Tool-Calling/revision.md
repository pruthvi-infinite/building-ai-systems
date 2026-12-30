# Revision Notes – Chapter 06: Tool Calling

## 1. Core flow

- Tool calling is a structured request from the model; it is not direct Python execution.
- Define tools with clear names, descriptions, and typed arguments.
- Use `bind_tools()` to expose schemas to the model.
- Inspect `AIMessage.tool_calls`.
- Resolve names through an explicit registry / allow-list.
- Validate arguments and authorization in the host.
- Execute LangChain `StructuredTool` objects with `tool.invoke(args)`.
- Return each result as a `ToolMessage` with the matching `tool_call_id`.
- Invoke the model again to synthesize the result or request another tool.

## 2. Responsibilities

| Model | Application / host |
|---|---|
| Understands user intent | Owns the tool registry |
| Decides whether a tool may help | Validates tool names and arguments |
| Proposes tool name and arguments | Enforces authorization and policy |
| Interprets returned observations | Executes tools and handles failures |
| Drafts a final answer | Enforces budgets, records metrics, and controls continuation |

**Remember:** the model proposes; the host authorizes and executes.

## 3. Tool-call message pattern

```python
llm_with_tools = llm.bind_tools(TOOLS)
ai_message = llm_with_tools.invoke(messages)

for tool_call in ai_message.tool_calls:
    tool = TOOL_REGISTRY[tool_call["name"]]
    result = tool.invoke(tool_call["args"])
    messages.append(
        ToolMessage(
            content=str(result),
            tool_call_id=tool_call["id"],
        )
    )

final_message = llm_with_tools.invoke(messages)
```

This is a conceptual pattern only. The production-like experiment implementations add allow-list checks, argument validation, configuration checks, exception handling, and execution budgets. Do not copy this simplified example as a complete secure implementation.

## 4. Experiment progression

| Stage | Remember |
|---|---|
| Baseline | Three local tools: calculator, mock weather, sample knowledge lookup |
| 01 – Multiple tools | Register local and external tools; process multiple calls and return matching ToolMessages |
| 02 – Validation/errors | Allow-list, validate inputs, check configuration, handle failures in a controlled way, test error paths |
| 03 – Execution control | Round/call/time budgets, stable duplicate-call signature, pending-call closure, partial-result preservation, tool-free finalization, metrics |
| 03 – Efficiency evaluation | Revised system instructions reduced unnecessary calls in the tested categories |
| 04 – Answer quality | Evaluate saved answers and expected tool selection separately; local Ollama judge used after Gemini quota failures |

## 5. Execution-control definitions

- **Tool-call round:** one model response containing one or more tool requests.
- **Individual tool call:** one tool operation.
- **Model invocation:** one request to the LLM, including tool-selection and finalization calls.
- **`max_tool_rounds`:** bounds tool-requesting model rounds.
- **`max_total_tool_calls`:** bounds individual tool executions.
- **`max_execution_seconds`:** cooperative wall-clock budget; it does not forcibly cancel a synchronous request already in progress.
- **`call_signature()`:** stable signature from tool name and normalized arguments; sorting JSON keys avoids insertion-order differences.
- **Graceful finalization:** stop further tool execution, close outstanding call IDs, preserve observations, and make one tool-free model call to summarize what is known and unknown.

Duplicate signature detection is not universal semantic duplicate detection. A repeated call can be legitimate in some tasks.

## 6. Evaluation results to remember

### Experiment 03 – 150-run controlled comparison

| Configuration | Prompt | Temperature | Tool calls | Average agent latency |
|---|---|---:|---:|---:|
| A | Original | 0.7 | 83 | 11.45 s |
| B | Revised | 0.7 | 32 | 7.91 s |
| C | Revised | 0.0 | 31 | 6.82 s |

- A → B: 61.4% fewer calls and about 30.9% lower average latency.
- A → C: 62.7% fewer calls and about 40.5% lower average latency.
- B → C: 32 to 31 calls; do not claim temperature alone caused all latency differences.
- The largest measured improvement came from the revised instructions, not simply lowering temperature.
- The revised prompt reduced calls for tested general-knowledge and conceptual questions while retaining calls for tested calculation and external-information tasks.

An earlier 60-run comparison is a separate experiment; do not combine its raw totals with this 150-run comparison.

### Experiment 04 – 50 successfully judged answers per configuration

| Metric | A | B | C |
|---|---:|---:|---:|
| Average answer quality | 4.62/5 | **4.66/5** | 4.63/5 |
| Factual accuracy (30 reference-based answers) | 4.93/5 | 4.90/5 | 4.93/5 |
| Tool-selection pass rate | 52% | **100%** | **100%** |

B was the strongest overall balance in this dataset; C had the lowest recorded agent latency. Factual accuracy excludes dynamic questions without captured raw tool observations. Failed historical judge rows must not be counted as zero scores; use successful rows only.

## 7. Evaluation concepts

- **LLM judge:** evaluates answer dimensions such as factual accuracy (where verifiable), relevance, completeness, and clarity.
- **Deterministic tool-selection check:** checks whether actual tool use matches the expected policy (`no_tool`, `calculator_optional`, or named tool).
- **Tool-selection pass does not prove answer correctness.**
- **High answer-quality score does not prove appropriate tool use.**
- Agent latency is measured during Experiment 03; it is not the judge's scoring latency.
- LLM judge scores can vary by model. Keep inputs/rubrics consistent and manually inspect samples.

## 8. Provider and rate-limit quick notes

- RPM / RPD = requests per minute / day.
- TPM / TPD = tokens per minute / day.
- ITPM / OTPM = input / output tokens per minute.
- ASH / ASD = audio seconds per hour / day where supported.
- A 429 must be inspected to identify the specific provider limit.
- Request pacing can reduce burst pressure but cannot replenish exhausted daily quotas.
- Ollama runs the judge locally and avoids hosted inference request quotas, but local compute and memory are finite.

## 9. Security checklist

- [ ] Explicit tool registry / allow-list.
- [ ] Argument validation and authorization independent of model judgment.
- [ ] No arbitrary code execution from model-supplied text.
- [ ] Treat user input and tool output as untrusted.
- [ ] Keep credentials in environment variables; do not commit `.env`.
- [ ] Per-tool timeouts, bounded retries, rate limits, and output-size limits.
- [ ] Idempotency and approval gates for consequential side effects.
- [ ] Metrics, traces, and audit logs.

For full context and the experiment evidence, see [`SUMMARY.md`](./SUMMARY.md) and the individual experiment summaries.
