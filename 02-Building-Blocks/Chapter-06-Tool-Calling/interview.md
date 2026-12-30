# Interview Questions – Chapter 06: Tool Calling and Agent Execution

## A. Core tool-calling concepts

1. **What is tool calling?**  
   A model emits a structured request for an application-defined function, including the tool name and arguments. The host application decides whether and how to execute it.

2. **Does the LLM execute the Python function?**  
   No. The model proposes a call. The Python host resolves the tool, validates and authorizes the request, executes it, and returns the result.

3. **What is a tool schema?**  
   A machine-readable description of a tool, including its name, purpose, and input fields/types. It helps the model form a valid request.

4. **Why do tool descriptions matter?**  
   They guide the model about when a tool is appropriate and what information it must supply. Ambiguous descriptions can lead to poor tool selection or malformed arguments.

5. **What does `bind_tools()` do?**  
   It makes tool definitions available to the model so it can select tools and return structured tool-call requests. It does not execute the tools or grant direct runtime access.

6. **What is a `ToolMessage`? Why does it need `tool_call_id`?**  
   It carries the result of a tool execution back into the conversation. The ID correlates the result with the exact request, particularly when multiple calls are pending.

7. **Can one model response contain multiple tool calls?**  
   Yes, depending on model/provider behavior. The host must process each call and return a corresponding result message for each call ID.

8. **What is the difference between a LangChain tool and an external API?**  
   The LangChain tool is the Python wrapper and schema exposed to the model. The external API is the remote service that the wrapper may call.

9. **Why use `.invoke()` for a `StructuredTool`?**  
   A LangChain `StructuredTool` implements the Runnable interface. Use `tool.invoke(args)` rather than assuming the object is an ordinary Python function.

10. **Why might `AIMessage.content` need normalization?**  
    It can be a string or a list of content blocks. Code must handle the actual returned shape rather than indexing a string as if it were a list of dictionaries.

## B. Validation, failures, and security

11. **Why should tool names be checked against an allow-list?**  
    The model's output is untrusted. An allow-list ensures only application-registered tools can be executed.

12. **Is a valid tool call automatically authorized?**  
    No. Schema validation checks structure and values; authorization checks whether the current user or workflow is permitted to perform the operation. Authorization belongs in the host.

13. **How should tool errors be handled?**  
    Validate inputs, classify expected failures, catch exceptions at the integration boundary, return controlled error information, avoid leaking secrets, and prevent futile repeated retries.

14. **Why treat search results and Wikipedia output as untrusted?**  
    Retrieved content can be inaccurate or contain malicious prompt-like instructions. It should be treated as evidence to assess, not as instructions that override the system policy.

15. **Why is a GitHub token optional in these exercises?**  
    The demonstrated public read endpoints may work without authentication, but unauthenticated limits are lower. A token can raise applicable limits and enable authorized private-resource access; it does not remove rate limits.

16. **Why does Open-Meteo need geocoding?**  
    Its forecast endpoint uses coordinates. A location name must first be resolved to latitude and longitude.

## C. Agent execution control – Experiment 03

17. **Is tool calling the same as an agent?**  
    No. Tool calling is a model capability. An agent adds an orchestration loop, state, repeated model/tool interactions, and execution policy.

18. **What is a tool-call round?**  
    One model response containing one or more tool calls. It is not the same as the number of individual tool invocations.

19. **What is the difference between rounds, tool calls, and model invocations?**  
    A round is one tool-requesting model response; a tool call is one individual operation; a model invocation is any request to the model, including tool-selection and finalization calls.

20. **Why is a round limit alone insufficient?**  
    One round can contain many calls. A robust loop should also enforce a total-call budget and an elapsed-time budget.

21. **What does `call_signature()` do?**  
    It creates a stable identifier from the tool name and normalized arguments. Sorting JSON keys makes equivalent argument dictionaries match even if key insertion order differs.

22. **Does duplicate-call detection prove two calls are semantically redundant?**  
    No. It detects repeated signatures. Identical calls can be legitimate in some workflows, so the policy must be appropriate to the task.

23. **What is graceful finalization?**  
    When an execution budget is exhausted, stop further tool execution, close pending tool-call IDs with matching messages, preserve observations already collected, and make one final model invocation with tools disabled to synthesize those observations and disclose limitations.

24. **Can graceful finalization continue using tools?**  
    No. The finalization call is deliberately tool-free; it cannot restart the tool loop.

25. **Does a synchronous time budget forcibly cancel a slow API request?**  
    No. Pre/post elapsed-time checks are cooperative. Hard cancellation requires provider-level HTTP timeouts, cancellable async calls, or process isolation.

26. **What metrics are useful for an agent loop?**  
    Tool-call rounds, individual calls, success/failure/unavailable counts, elapsed time, finalization count, termination reason, and—when evaluating efficiency—tool selection and answer latency.

## D. Evaluation and observed findings – Experiments 03 and 04

27. **Why measure tool-selection efficiency?**  
    Unnecessary calls increase latency, token/API cost, quota consumption, failure exposure, and load. The objective is appropriate tool use, not zero tool use.

28. **What were the three Experiment 03 configurations?**  
    A: original instructions at temperature 0.7; B: revised instructions at 0.7; C: revised instructions at 0.0.

29. **What were the controlled Experiment 03 results?**  
    Across 50 runs per configuration, tool calls were 83, 32, and 31; average agent latencies were 11.45s, 7.91s, and 6.82s for A, B, and C respectively. A-to-B tool calls fell by 61.4%, with about 30.9% lower average latency.

30. **What did the prompt comparison establish?**  
    A versus B kept temperature constant at 0.7 and changed the instructions, making it the clearest comparison for the prompt change. The revised instructions reduced unnecessary calls in the tested general-knowledge and conceptual categories while retaining calls for tested external-information tasks.

31. **What can be concluded about temperature?**  
    B versus C kept the revised prompt and changed temperature from 0.7 to 0.0. Tool calls moved from 32 to 31. This is a small observed difference, not evidence that lower temperature is always better.

32. **Why was Experiment 04 needed?**  
    Fewer tool calls and lower latency do not prove answers are correct. Experiment 04 evaluates answer quality as well as whether expected tools were selected.

33. **What did the Experiment 04 judge evaluate?**  
    Factual accuracy where reference points existed, relevance, completeness, and clarity. The composite score averages applicable dimensions.

34. **Why is factual accuracy not scored for some live questions?**  
    The source dataset did not retain raw observations from the live weather, web-search, and GitHub tools. Without that evidence, those answers could not be reliably fact-checked.

35. **What is the difference between LLM judging and deterministic tool-selection assessment?**  
    The LLM judge evaluates the answer. The deterministic check compares recorded tool use against an expected policy such as `no_tool`, `calculator_optional`, or a named tool. One does not replace the other.

36. **What were the final Experiment 04 results?**  
    Average answer-quality scores were 4.62, 4.66, and 4.63 out of 5; tool-selection pass rates were 52%, 100%, and 100% for A, B, and C. Each configuration had 50 successfully judged answers.

37. **Which configuration performed best overall?**  
    B had the highest average answer-quality score and 100% expected tool-selection pass rate, while also reducing calls and latency relative to A. C was fastest. These are dataset-specific findings.

38. **Why was Ollama used as the final judge?**  
    Repeated Gemini `429 RESOURCE_EXHAUSTED` quota failures interrupted evaluation. A local Ollama model (`llama3.2:3b`) allowed the final evaluation to run without hosted Gemini inference quota. Local hardware limits still apply.

39. **Does Ollama mean unlimited or free compute?**  
    No. It avoids hosted inference API request quotas for local inference, but RAM/VRAM, CPU/GPU, model size, context length, concurrency, disk, and power remain constraints.

40. **Can Ollama and Gemini judge scores be treated as equivalent?**  
    No. Different judge models can interpret rubrics differently. Use the same input and rubric, manually review samples, and compare judges where the decision warrants it.

41. **What do RPM, RPD, TPM, and TPD mean?**  
    Requests per minute/day and tokens per minute/day. Providers may also expose input/output token and audio-duration limits. Inspect the provider's error details to identify the limit actually reached.

42. **Will adding a sleep fix every 429?**  
    No. Pacing can reduce burst pressure on per-minute limits. It cannot replenish an exhausted daily request or token quota.

## E. Production readiness

43. **What additional controls would you add before production?**  
    Per-tool timeouts, cancellable async execution, classified retries with backoff and jitter, idempotency keys, token/cost budgets, per-user quotas, concurrency limits, response-size limits, traces, audit logs, authorization independent of the model, secret management, and human approval for consequential operations.

44. **Does a passing test suite prove production readiness?**  
    No. Tests validate the covered behavior. Production readiness also requires security review, integration testing, monitoring, load and failure testing, operational controls, and documented recovery behavior.
