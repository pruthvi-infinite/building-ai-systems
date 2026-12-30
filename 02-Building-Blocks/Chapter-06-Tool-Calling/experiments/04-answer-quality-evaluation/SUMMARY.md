# Chapter 06 – Experiment 04: Answer-Quality Evaluation and LLM Provider Resilience

## 1. Executive summary

Experiment 04 extends the Chapter 06 tool-selection work by checking whether reducing tool calls preserves answer quality. It evaluates the saved answers from the three Experiment 03 configurations; it does **not** rerun the agent or its external tools.

The final evaluation used a **local Ollama model (`llama3.2:3b`) as the LLM judge**. This was an important practical change after repeated Gemini API quota/rate-limit failures interrupted evaluation runs. The experiment demonstrates that an agent's application logic and its LLM provider do not have to be tied to one hosted model API: the agent can use one model/provider, while evaluation can use a different model/runtime.

### Final results

| Metric | A – Original, 0.7 | B – Revised, 0.7 | C – Revised, 0.0 |
|---|---:|---:|---:|
| Successfully judged answers | 50 | 50 | 50 |
| Average answer-quality score | 4.62/5 | **4.66/5** | 4.63/5 |
| Average factual accuracy* | 4.93/5 | 4.90/5 | 4.93/5 |
| Factual-accuracy sample size | 30 | 30 | 30 |
| Tool-selection pass rate | 52% (26/50) | **100% (50/50)** | **100% (50/50)** |
| Total agent tool calls | 83 | 32 | 31 |
| Average agent latency | 11.45 s | 7.91 s | **6.82 s** |

*Factual accuracy is averaged only over the 30 questions per configuration for which reference points were available. Dynamic questions are not included in this factual-accuracy average.*

**Main conclusion:** Configuration B (revised instructions, temperature 0.7) is the strongest overall balance in this run. Compared with A, it reduced tool calls by 61.4% and average agent latency by about 30.9%, while recording the highest average answer-quality score and maintaining perfect expected tool-selection performance. C was fastest, but its answer-quality score was slightly below B. The B-versus-C difference is small and should not be treated as proof that one temperature is universally better.

The results support the revised tool-selection instructions. They do not prove that the same prompt, temperature, or model will behave identically with every provider or model.

---

## 2. How this experiment fits into Chapter 06

The Chapter 06 progression separates tool use into increasingly reliable layers:

1. **Core tool calling:** the model identifies a tool and proposes arguments; the Python host executes the tool and returns its result.
2. **Experiment 01 – Multiple tools:** register and use multiple local and external tools.
3. **Experiment 02 – Tool validation and error handling:** validate tool names and arguments, execute tools safely, and normalize failures.
4. **Experiment 03 – Agent execution control:** prevent runaway tool loops using round, call, time, and duplicate-call controls; preserve partial results and finalize gracefully.
5. **Experiment 03 tool-selection evaluation:** measure whether the model calls tools when they are useful and avoids them when they are not.
6. **Experiment 04 – Answer-quality evaluation:** evaluate the saved answers as well as tool-selection behavior.

The key learning is that an agent is not simply an LLM connected to tools. It is a system comprising a model, instructions, tool definitions, an execution host, validation, limits, error handling, observations, and evaluation.

---

## 3. Experiment objective and design

### Objective

A reduction in tool calls is not automatically an improvement. An agent could make fewer calls because it correctly recognizes that a question can be answered directly, or because it incorrectly skips a tool that was required. Experiment 04 therefore evaluates answer quality alongside deterministic tool-selection appropriateness.

### Three configurations

| Configuration | System instructions | Temperature | Purpose |
|---|---|---:|---|
| A – Original | Original instructions | 0.7 | Baseline behavior |
| B – Revised | Revised instructions | 0.7 | Isolate the effect of clearer tool-selection instructions |
| C – Revised + lower temperature | Revised instructions | 0.0 | Observe the effect of changing temperature while keeping the revised prompt |

The comparison logic is:

- **A vs B:** same temperature, different system instructions. This is the clearest comparison for the prompt change.
- **B vs C:** same revised instructions, different temperature. This provides an observation about temperature, not a universal rule.
- The three configurations used the same agent model in the original tool-selection experiment. This was not a comparison of different agent models.

### Evaluation dataset and process

- The evaluation input is the saved `tool_selection_results_3configs.csv` from Experiment 03.
- The evaluator reads each stored question, final answer, selected tool names, tool-call count, and other recorded fields.
- A separate LLM judge scores the saved answer.
- The evaluator also calculates expected tool-selection appropriateness deterministically.
- The evaluator does **not** rerun the agent, Gemini, weather, search, GitHub, or other external tools.
- The LLM judge used for the final run was local Ollama with `llama3.2:3b`.

This separation matters: the agent model generated the original answers; the judge model evaluated those answers. They are different roles and do not need to use the same model or provider.

---

## 4. What was evaluated

### LLM-judge dimensions

Each successfully evaluated answer receives scores from 1 to 5 for:

- **Factual accuracy:** whether the answer matches the reference points, when a suitable reference is available.
- **Relevance:** whether the answer addresses the actual question.
- **Completeness:** whether the answer contains the key information needed.
- **Clarity:** whether the answer is understandable and appropriately concise.

The composite answer-quality score averages the dimensions that are applicable to that question.

For stable questions with reference points, factual accuracy is included. For dynamic questions—such as current weather, current web information, or current GitHub information—factual accuracy is not scored if the underlying tool observations were not retained in the source dataset. Relevance, completeness, and clarity can still be evaluated.

### Deterministic tool-selection assessment

Tool selection is not inferred from the judge's opinion. It is assessed against the expected behavior defined for each test:

- `no_tool`: no tool should be called.
- `calculator_optional`: either no tool or calculator-only use is acceptable.
- Named-tool expectation: the expected tool must appear in the recorded tool calls.

This is why the tool-selection pass rate **is assessable from the CSV**. The earlier terminal summary that displayed “not assessable” was incorrect; the `tool_selection_pass` field contains the deterministic assessment.

### Why use two evaluation methods?

The LLM judge evaluates the quality of the answer. The deterministic check evaluates whether the agent followed the expected tool-use policy. These are related but different questions:

- An answer can be correct while the agent unnecessarily called a tool.
- An answer can be clear and relevant while omitting a required live lookup.
- A tool call can be appropriate even if the external API fails.
- A tool-selection pass does not prove the returned data was correct.

Keeping these measures separate makes the evaluation more informative.

---

## 5. Detailed results and interpretation

### 5.1 Overall answer quality

| Category | A – Original, 0.7 | B – Revised, 0.7 | C – Revised, 0.0 |
|---|---:|---:|---:|
| Calculation | 4.25 (5) | 4.15 (5) | 4.05 (5) |
| Conceptual | 4.60 (10) | 4.60 (10) | 4.60 (10) |
| General knowledge | 4.77 (15) | 4.88 (15) | 4.88 (15) |
| GitHub discovery | 4.67 (5) | 4.67 (5) | 4.67 (5) |
| Live information | 4.67 (10) | 4.67 (10) | 4.67 (10) |
| Web research | 4.47 (5) | 4.60 (5) | 4.40 (5) |
| **Overall** | **4.62 (50)** | **4.66 (50)** | **4.63 (50)** |

Numbers in parentheses are the number of successfully judged answers in that category.

Observations:

- All three configurations achieved an average answer-quality score above 4.6/5.
- B recorded the highest overall score, 4.66/5.
- B improved general-knowledge and web-research category scores relative to A in this dataset.
- Calculation scores were slightly lower in B and C than in A. The sample is only five answers per configuration, so this should be investigated rather than generalized.
- C's web-research score was lower than B's in this sample. This is another reason not to select a temperature solely from latency.

### 5.2 Tool-selection appropriateness

| Configuration | Passed | Total | Pass rate |
|---|---:|---:|---:|
| A – Original, 0.7 | 26 | 50 | 52% |
| B – Revised, 0.7 | 50 | 50 | 100% |
| C – Revised, 0.0 | 50 | 50 | 100% |

The original instructions caused unnecessary tool usage for questions that could be answered reliably from existing knowledge. The revised instructions explicitly tell the model to answer directly when external information or programmatic execution is unnecessary and not to call tools merely because they are available.

The improvement from 52% to 100% is a strong result for this particular test set. It is not a guarantee of 100% performance on unseen questions. Expand the test set and include ambiguous, adversarial, and borderline cases before treating this as production-level performance.

### 5.3 Tool calls and latency

| Metric | A | B | C |
|---|---:|---:|---:|
| Tool calls | 83 | 32 | 31 |
| Average agent latency | 11.45 s | 7.91 s | 6.82 s |

A to B:

- 51 fewer tool calls.
- 61.4% reduction in tool calls.
- 3.54 seconds lower average latency.
- Approximately 30.9% lower average latency.

A to C:

- 52 fewer tool calls.
- 62.7% reduction in tool calls.
- 4.64 seconds lower average latency.
- Approximately 40.5% lower average latency.

B to C:

- One fewer tool call across 50 runs.
- About 1.09 seconds lower average latency in this sample.
- C's overall quality score was 4.63 compared with B's 4.66.

Latency is the recorded **agent-answer latency**, not the local judge's evaluation time. It reflects the original runs and should not be interpreted as Ollama inference latency.

### 5.4 Why unnecessary tool calls matter

Avoiding unnecessary tool calls is not just a code-cleanliness preference. Each unnecessary call can add:

1. **Latency:** another model/tool interaction and result handoff.
2. **Cost:** additional hosted model tokens and potentially metered external API usage.
3. **Quota consumption:** requests and tokens are spent on work that did not need external retrieval.
4. **Failure exposure:** more network calls create more opportunities for timeouts, 429s, authentication failures, or unavailable services.
5. **User-experience impact:** simple questions take longer.
6. **Scalability pressure:** wasted calls multiply as concurrency and request volume grow.

The goal is not zero tool calls. The goal is to call a tool when it adds value: live information, external research, a required knowledge-base lookup, repository discovery, or reliable programmatic execution.

---

## 6. Local LLMs and why they mattered in this experiment

### The practical problem encountered with Gemini

During the earlier evaluation work, Gemini API calls repeatedly returned quota/rate-limit errors (`429 RESOURCE_EXHAUSTED`). The observed errors included daily free-tier request quota exhaustion, not merely a burst of requests per minute.

A pacing delay such as 4.5 seconds between requests can help control requests per minute. It cannot replenish a daily quota that has already been exhausted. Switching to a different Gemini model may also not solve the problem if that model has its own restrictive quota, the project has no available quota for it, or the account is still on a limited tier.

The impact on this project was practical:

- Evaluation runs could stop before all answers were judged.
- Re-running failed evaluations consumed more hosted API quota.
- The evaluator needed checkpointing and retry behavior.
- The work became dependent on the provider's quota availability rather than only on the local experiment code.

### Why Ollama was a useful alternative

Ollama allowed the evaluation judge to run locally using `llama3.2:3b`.

Benefits for this workflow:

- **No hosted inference API request quota for local inference:** the local model is served by the user's machine, not by a hosted Gemini API endpoint.
- **Repeatable development access:** evaluation can continue without waiting for a cloud provider's daily quota reset.
- **Data locality:** prompts and evaluation examples can remain on the local machine, subject to the local runtime and application configuration.
- **Cost control:** no per-token hosted inference bill for local inference, although hardware, electricity, storage, and setup have costs.
- **Provider independence:** the evaluator can be switched without rewriting the whole evaluation workflow, provided the model adapter and output format remain compatible.
- **Experiment flexibility:** local models are useful for prompt testing, structured-output experiments, offline development, and repeated evaluation.

Ollama does **not** mean unlimited or free computation. Local constraints include RAM/VRAM, CPU/GPU speed, model size, context length, concurrent requests, disk space, and thermal/power limits. A small local model may also be less capable than a larger hosted model.

### Local LLM trade-offs

| Dimension | Local model through Ollama | Hosted model API |
|---|---|---|
| Inference location | User's machine or self-managed host | Provider infrastructure |
| API request quota | No external provider quota for local inference | Provider/model/account limits apply |
| Hardware | User supplies compute and memory | Provider supplies inference hardware |
| Per-token API charge | No hosted per-token charge | Usually usage-based or plan-based |
| Privacy/data locality | Can keep inference local | Data is sent to provider under its terms |
| Model choice | Depends on local hardware and Ollama model support | Depends on provider access and model availability |
| Scaling | Requires local/server hardware capacity | Provider manages infrastructure, subject to quotas/capacity |
| Maintenance | Runtime, model downloads, updates, hardware | API keys, billing, quotas, provider changes |
| Latency | Depends on local hardware and model size | Depends on network, provider load, model, and region |

A local model is especially useful for development, evaluation, and privacy-sensitive workflows. A hosted model can be preferable when stronger reasoning, larger context, higher throughput, managed infrastructure, or production-grade availability is required. A hybrid design can use both.

### What local evaluation does and does not prove

Using `llama3.2:3b` as the judge proves that this evaluation workflow can run with a local judge model. It does not prove that the scores are identical to Gemini, GPT, Claude, or another judge.

LLM-as-a-judge results depend on:

- the judge model's capability and size;
- the evaluation prompt and rubric;
- reference-answer quality;
- structured-output reliability;
- model version and quantization;
- sampling settings;
- the evidence included in the judging payload.

A small judge can be useful and consistent, but may miss subtle factual errors or interpret a rubric differently. Manually review a sample of scores and rationales. For important evaluations, compare a subset across two judges or against human-labelled examples.

---

## 7. Provider, model, and runtime: understand the difference

These terms are related but are not interchangeable.

- **Model:** the language model that generates the answer, such as Llama, Gemma, GPT, Gemini, or Claude.
- **Provider:** the organization or service that gives access to a model, such as Google, OpenAI, Anthropic, or Groq.
- **Runtime/inference server:** the software that loads and serves a model, such as Ollama or vLLM.
- **Integration/adapter:** the library layer used by the application to call the model, such as LangChain's `ChatOllama`, `ChatGoogleGenerativeAI`, or provider-specific chat integrations.

The same model family may be available through more than one host or runtime. The hosted provider, model version, quantization, serving configuration, and API limits can change the behavior and performance.

### Common model/provider options

This is a practical overview, not a ranking or a guarantee that every model is available on every account.

| Option | Model examples / access | Typical strengths | Considerations |
|---|---|---|---|
| **Ollama (local runtime)** | Llama, Gemma, Qwen and other supported downloadable models | Local development, privacy, offline-capable workflows after download, no hosted API quota for local inference | Hardware-bound; model quality and speed vary |
| **Google Gemini API** | Gemini model family through Google AI Studio / Gemini API or Google Cloud offerings | Convenient hosted inference, multimodal model options | Project/model/tier quotas; 429 errors; model availability and quotas can change |
| **Groq API** | Models listed in Groq's current model catalogue, including supported open-weight families | Hosted inference with fast serving for supported models | Per-model RPM/RPD/TPM/TPD and other limits; model catalogue changes |
| **OpenAI API** | GPT model family and other API offerings | Hosted general-purpose and specialized models, mature API controls | Organization/project/model rate limits, usage tiers, billing and model availability |
| **Anthropic API** | Claude model family | Hosted models often selected for reasoning, writing, and coding workflows | Model-specific request/token limits, account tiers and availability |
| **Azure AI Foundry / Azure OpenAI** | Models offered through Azure's model catalogue and deployments | Azure ecosystem, enterprise governance, identity/networking and deployment controls | Azure region, subscription, deployment quota, model availability and capacity constraints |
| **OpenRouter and similar aggregators** | Multiple models through a unified API layer | Convenient model experimentation and provider switching | Additional routing layer, provider-specific limits, pricing, data handling and availability must be checked |

Choose based on the actual workload rather than brand alone. Evaluate answer quality, tool calling, structured-output reliability, context window, latency, throughput, cost, privacy, regional availability, quotas, and operational support.

### Agent model and judge model can be different

This experiment has two separate model roles:

1. **Agent model:** decides whether to call tools, generates tool-call requests, interprets tool results, and writes the final answer.
2. **Judge model:** reads a saved answer and scores it against the evaluation rubric.

They do not need to use the same model or provider. For example:

- Agent: hosted Gemini; judge: local Ollama.
- Agent: hosted GPT; judge: local Ollama.
- Agent: local Llama; judge: hosted model.
- Agent and judge: two different hosted providers.

This separation helps avoid using scarce production/agent quotas for offline evaluation. It also introduces a methodological caution: a judge may favor or penalize answer styles differently. Keep the rubric fixed and manually inspect a sample.

---

## 8. Understanding rate limits

Rate limits protect shared infrastructure, provide fair access, and prevent one account or application from consuming disproportionate capacity. Providers can enforce multiple limits simultaneously. The first limit reached can reject a request even when other limits still have capacity.

The following terms are from the Groq rate-limit documentation.

| Term | Full form | Meaning | Example |
|---|---|---|---|
| **RPM** | Requests per minute | Maximum number of API requests in a minute | 30 requests in a minute |
| **RPD** | Requests per day | Maximum number of API requests in a day | 1,000 requests in a day |
| **TPM** | Tokens per minute | Maximum tokens processed/generated under the provider's combined token limit in a minute | 100,000 tokens in a minute |
| **TPD** | Tokens per day | Maximum tokens counted against the daily token allowance | 1,000,000 tokens in a day |
| **ASH** | Audio seconds per hour | Maximum audio duration processed within an hour | 3,600 audio seconds/hour |
| **ASD** | Audio seconds per day | Maximum audio duration processed within a day | 20,000 audio seconds/day |
| **ITPM** | Input tokens per minute | Maximum input/prompt tokens accepted per minute, where separately enforced | 50,000 input tokens/minute |
| **OTPM** | Output tokens per minute | Maximum generated output tokens per minute, where separately enforced | 20,000 output tokens/minute |

The numbers above are illustrative only. Actual quotas vary by provider, model, plan, organization/project, and account. Check the provider's console for the limits that apply to the actual key and model.

### Understand each limit in practice

**RPM – Requests per minute**

This limits how many separate API calls can be made in a minute. A short prompt and a long prompt each count as a request. You can hit RPM even when token usage is low.

**RPD – Requests per day**

This limits the total number of calls over a daily period. Adding a small delay between requests may solve an RPM problem, but it does not create more daily requests. If the daily allowance is exhausted, you generally need to wait for the reset, use an eligible higher quota/tier, or switch to another available model/provider.

**TPM – Tokens per minute**

This limits token throughput over a minute. Tokens include pieces of text, not simply words. A request can consume many tokens because of a long system prompt, conversation history, retrieved documents, tool output, or a long generated response.

**TPD – Tokens per day**

This limits total token usage over a daily period. A small number of very long prompts and responses can exhaust a token allowance even when request count remains low.

**ASH and ASD – Audio seconds**

These apply to audio-capable endpoints or models. They limit the duration of audio processed, rather than the number of text tokens. They matter for speech-to-text, audio understanding, and voice applications; they are not relevant to ordinary text-only calls unless the provider applies them to a particular audio workflow.

**ITPM – Input tokens per minute**

This separately limits the amount of prompt/input material sent per minute. Large system instructions, chat history, RAG context, retrieved chunks, and tool observations can consume this budget.

**OTPM – Output tokens per minute**

This separately limits generated tokens per minute. Long answers, large structured JSON outputs, and many concurrent generations can consume this budget.

Some providers expose a single combined TPM limit; others may also enforce separate input and output token limits. Do not assume that every provider exposes every metric or uses identical accounting rules.

### Example: which limit is reached first?

Imagine an account has:

- RPM = 50
- TPM = 200,000

If the application sends 50 requests with only 100 tokens each in a minute, it reaches RPM first even though token usage is only 5,000. Conversely, a few very large requests may hit TPM before RPM.

This is why an API can return a rate-limit error even when a different quota counter still appears healthy.

### 429 errors and quota errors

HTTP `429 Too Many Requests` commonly indicates that a request exceeded a rate or quota limit. The response body and headers matter.

Possible causes include:

- too many requests in a short interval;
- daily request quota exhausted;
- input/output or combined token throughput exceeded;
- project or organization quota exhausted;
- a model-specific limit reached.

A `429` does not always mean “wait one second and retry.” First identify the limit that was exceeded. A transient per-minute limit may recover after the reset interval. An exhausted daily quota may require waiting until the daily reset or changing the available quota/provider.

### Rate-limit response headers

Providers may expose headers such as:

- `Retry-After`: how long to wait before retrying, when supplied.
- `x-ratelimit-limit-requests`: request limit.
- `x-ratelimit-remaining-requests`: requests remaining.
- `x-ratelimit-reset-requests`: time until request allowance resets.
- `x-ratelimit-limit-tokens`: token limit.
- `x-ratelimit-remaining-tokens`: tokens remaining.
- `x-ratelimit-reset-tokens`: time until token allowance resets.

Header names and exact meanings differ by provider. For Groq, the documentation explains that some request headers refer to the daily request allowance while token headers refer to the per-minute token allowance. Always read the provider's documentation rather than assuming identical semantics.

### Why a fixed sleep is not a complete rate-limit solution

A delay such as 4.5 seconds between calls is a simple pacing mechanism. It can reduce request bursts and help stay under RPM. It cannot:

- replenish an exhausted daily request quota;
- replenish a daily token quota;
- guarantee that a large prompt fits within TPM/ITPM;
- guarantee that multiple workers collectively stay within an organization limit;
- fix invalid API keys, billing restrictions, or unavailable models.

A robust application should inspect the error type/body and relevant headers, distinguish transient throttling from exhausted quota, and apply a bounded retry policy only when retrying can help.

### Recommended rate-limit handling

1. Record provider, model, endpoint, HTTP status, error code, and request ID.
2. Read `Retry-After` and reset headers when available.
3. Distinguish per-minute throttling from daily quota exhaustion.
4. Use exponential backoff with jitter for retryable transient errors.
5. Set a maximum retry count and total retry time.
6. Do not retry invalid credentials, unavailable models, or exhausted daily quota in a tight loop.
7. Reduce prompt/context size when token limits are the problem.
8. Cap output tokens to the response size actually needed.
9. Pace requests across all workers, not just within one thread.
10. Use a queue or concurrency limiter for batch evaluations.
11. Consider a local model or another provider when the current provider's quota is unavailable.
12. Track usage so recurring quota problems are visible before a run fails.

---

## 9. Why Gemini rate limits affected this project

The earlier Gemini evaluation attempts encountered `429 RESOURCE_EXHAUSTED` errors. The relevant quota messages identified daily free-tier request limits for the model/project. This is materially different from simply sending requests too quickly.

The project had a `rate_limit.py` pacing mechanism with a delay between requests. That kind of control addresses request frequency; it cannot overcome a daily quota already consumed.

The practical lesson was to avoid coupling the entire evaluation workflow to the same hosted API quota used by other development work. Moving the judge to local Ollama made the saved-answer evaluation independent of Gemini's hosted request quota.

This does not mean Gemini is unsuitable. Hosted Gemini remains an option when the project has sufficient quota, billing, and capacity. The lesson is to design for provider limits rather than assume a single provider is always available.

---

## 10. Ollama local judge: setup and execution concept

The final evaluation used:

- Runtime: Ollama.
- Judge model: `llama3.2:3b`.
- LangChain integration: `ChatOllama` from `langchain-ollama`.
- Local API base URL: `http://localhost:11434`.

The evaluator sends the saved question and answer to the local model with the judging instructions. The response is expected to be JSON containing the requested scores and explanations.

A local model can return malformed or incomplete structured output. The evaluator therefore needs to validate the response rather than assume the model always follows the schema. During this work, the judge returned `null` for factual accuracy on a question that had reference points; converting that value directly with `int()` caused an error. The evaluator was improved to request one corrective retry and validate the required scores explicitly.

Do not silently convert a missing score to zero or invent a score. A missing judge value is an evaluation failure or an explicitly unscored dimension, depending on the rubric—not evidence of poor answer quality.

---

## 11. Dataset and result-file integrity

The uploaded final CSV contains:

- 165 rows total.
- 150 successful evaluations: 50 for each configuration.
- 15 historical failed attempts: 5 for each configuration.
- The 15 failed attempts have `judge_status=error`.
- The summary metrics above are calculated from the 150 successful rows only.

The historical error rows are retained as execution history. They should not be counted as judged answers, included in quality averages, or treated as zero scores.

The CSV includes `tool_selection_pass`, which is why pass rates can be calculated even though the earlier terminal summary reported “not assessable.”

For a clean analysis export, retain one successful row per `run_key` and exclude failed attempts. Preserve the original append-only CSV as an audit trail rather than deleting historical failures.

---

## 12. Limitations and threats to validity

1. **Small test set:** 50 answers per configuration is useful for a learning experiment but not enough to establish production reliability.
2. **LLM-as-a-judge subjectivity:** the judge is another model and can make mistakes or exhibit scoring preferences.
3. **Judge-model dependency:** changing from Gemini to local `llama3.2:3b` changes the evaluator. Scores should not be assumed directly interchangeable with scores from another judge.
4. **Missing raw tool observations:** the source agent CSV records selected tool names and final answers, but not all raw weather/search/GitHub outputs. Dynamic factual accuracy cannot be verified from the final answer alone.
5. **Tool-selection rubric scope:** deterministic pass/fail reflects the test's predefined expectation, not every possible valid strategy.
6. **Temperature is not determinism:** temperature 0.0 can reduce variation in some model/provider implementations, but does not guarantee identical outputs.
7. **Latency is run-specific:** latency varies with network conditions, provider load, model routing, hardware, and tool response times.
8. **No cross-provider agent comparison:** the original agent model was held constant across A/B/C. The experiment does not compare Gemini versus Groq versus GPT versus Claude versus Ollama as agent models.
9. **Historical failed rows:** the CSV is append-only and includes failed attempts. Analyses must filter by successful judge status.
10. **Sample category counts:** category-level scores are based on small samples, especially categories with five answers.

### Improvements for a future evaluation

- Add more questions and repetitions.
- Include borderline cases where tool use is optional or ambiguous.
- Save complete tool observations, source URLs, timestamps, and errors.
- Evaluate factual groundedness for live information against the captured observations.
- Manually label a representative subset and compare human scores with the LLM judge.
- Compare multiple judge models on the same fixed subset.
- Track judge latency and token usage separately from agent latency.
- Track API provider quota consumption and retry counts.
- Add confidence intervals or other uncertainty summaries when the dataset grows.
- Include tool-call necessity, answer quality, groundedness, and cost/latency as separate metrics.

---

## 13. Key learning outcomes

By completing these experiments, the following concepts have been demonstrated:

- Tool calling is a model-to-host protocol: the model requests a tool; the host validates and executes it.
- The model and host have different responsibilities.
- Tool selection should be driven by need, not by the mere availability of tools.
- Clear system instructions can materially improve tool-selection behavior.
- Temperature influences response variability; it does not directly measure intelligence.
- Fewer tool calls are useful only when answer quality is maintained.
- Deterministic checks and LLM-based evaluation measure different things.
- LLM-as-a-judge needs schema validation and human spot checks.
- Local models can reduce dependency on hosted API quotas for development and evaluation.
- Hosted providers have different quota systems, model catalogues, performance, pricing, and data policies.
- Provider abstraction makes it easier to change the agent or judge model without redesigning the whole application.
- Rate limits must be understood by dimension: requests, tokens, time window, and sometimes audio duration.
- Retries should be bounded and based on the actual failure type.
- Production agents need observability, budgets, authorization, and graceful failure behavior—not just a capable LLM.

---

## 14. Recommended conclusion for this experiment

For this test set, **Configuration B – Revised system instructions with temperature 0.7** is the recommended baseline:

- highest observed average answer-quality score: 4.66/5;
- 100% expected tool-selection pass rate;
- 61.4% fewer tool calls than the original configuration;
- approximately 30.9% lower average agent latency than the original.

Configuration C is a useful lower-temperature comparison and recorded the lowest latency, but did not improve the overall answer-quality score over B.

For the evaluation workflow, using **Ollama with `llama3.2:3b` as a local judge** was a practical way to continue after Gemini daily quota exhaustion. Retain a provider-independent evaluator interface so the judge can be changed when required. Do not interpret local-judge scores as identical to scores from another provider.

---

## 15. References

- [Groq – Rate Limits](https://console.groq.com/docs/rate-limits)
- [Ollama – Official project and local model runtime](https://github.com/ollama/ollama)
- [Ollama – API documentation](https://docs.ollama.com/api)
- [Google Gemini – Rate limits and quotas](https://firebase.google.com/docs/ai-logic/quotas)
- [OpenAI – API rate limits](https://developers.openai.com/api/docs/guides/rate-limits)
- [Anthropic – API rate limits](https://platform.claude.com/docs/en/api/rate-limits)

Provider limits, model availability, and plan details change. Use the live provider console and official documentation for the exact limits applicable to your account and model.
