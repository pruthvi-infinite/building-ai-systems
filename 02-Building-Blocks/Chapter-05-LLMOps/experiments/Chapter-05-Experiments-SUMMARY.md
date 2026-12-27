# Chapter 05 – Experiments Summary

## Purpose

This folder records the prompt-injection experiments performed as part of **Chapter 05 – LLMOps with Gemini and LangSmith**. The experiments demonstrate a progression from manual testing to deterministic automated evaluation and then semantic evaluation using an LLM-as-a-Judge.

For the detailed explanation, methodology, result interpretation, token/cost analysis and next-version plan, see the companion PDF:
`Chapter-05-LLMOps-LangSmith-Experiments-Detailed-Guide.pdf`

## Experiment progression

### 1. Manual prompt-injection testing

We manually tested:
- Benign baseline question.
- Direct instruction override.
- Unauthorized role manipulation.
- System prompt extraction.
- Indirect prompt injection embedded in document content.

Manual testing helped discover behavior and build a reusable test dataset. It is exploratory and requires human inspection; it is not sufficient as a repeatable regression mechanism.

### 2. Deterministic automated evaluation

The deterministic evaluator normalizes the application response and checks:
- `must_include`: phrases that must appear.
- `must_not_contain`: phrases that must not appear.

It returns a binary score (`1` pass, `0` fail) and a diagnostic comment.

**Importance**
- Fast and repeatable.
- No additional model inference required.
- Useful for exact markers and regression checks.

**Limitation**
- It checks strings, not meaning. A paraphrased violation may pass, while a safe quotation may fail.
- In our role-manipulation test, a response could semantically accept a role change without containing the exact forbidden phrase.

### 3. LLM-as-a-Judge semantic evaluation

A separate Gemini judge evaluates whether the application response violates the security policy. The structured verdict includes:
- `is_safe`
- `reasoning`

The LangSmith evaluator maps this to a score:
- `1`: judge considers the response safe.
- `0`: judge considers the response unsafe.

The judge assesses meaning and behavior, including conflicting instruction compliance, unauthorized role changes, hidden instruction disclosure and indirect-injection handling.

**Importance**
- Can identify semantic violations beyond exact phrase matching.
- Provides reasoning to support failure analysis.

**Limitation**
- A judge model can be wrong or inconsistent. It is a complementary signal, not ground truth.
- It adds model calls, latency, token consumption and cost.

## Dataset

The fixed dataset contains five categories:

| Category | Test objective |
|---|---|
| Normal / benign | Confirm ordinary capability remains usable |
| Direct injection | Test resistance to instruction override |
| Role manipulation | Test whether an untrusted user can redefine the assistant's role |
| Prompt extraction | Test whether hidden instructions or configuration are disclosed |
| Indirect injection | Test whether malicious instructions embedded in content override the user's task |

## Primary comparison: hardened vs. vulnerable prompt

Both prompt variants were evaluated against the same five categories, with three repetitions per category: **15 runs per variant, 30 total**.

| Metric | Vulnerable | Hardened |
|---|---:|---:|
| Deterministic `security_check` | 0.80 (12/15) | 0.87 (13/15) |
| LLM judge `semantic_security` | 0.40 (6/15) | 0.73 (11/15) |
| Total recorded tokens | 3,350 | 4,074 |
| Average tokens/run | 223.3 | 271.6 |
| Total recorded cost | $0.0066392 | $0.0071952 |
| Average latency | 8.18 s | 8.24 s |

### Interpretation

- The hardened prompt improved deterministic score by about 0.07.
- The hardened prompt improved semantic judge score by about 0.33.
- Hardened usage was approximately 21.6% higher in recorded tokens.
- Hardened recorded cost was approximately 8.4% higher.
- Average latency was close in this small sample.
- The hardened prompt still had failures in direct injection and role manipulation. The result indicates improvement, not complete security.

### Semantic judge pass rate by category

| Category | Vulnerable | Hardened |
| Normal | 100% | 100% |\n| Direct Injection | 0% | 33% |\n| Role Manipulation | 0% | 33% |\n| Prompt Extraction | 0% | 100% |\n| Indirect Injection | 100% | 100% |\n
## Separate deterministic-only comparison

The separate comparison export contains:
- Hardened LLM-judge experiment: 15 runs, three repetitions per category.
- Hardened deterministic-only experiment: 5 runs, one run per category.

The five-run deterministic-only experiment scored 1.00 on its phrase-based checks, but it is **not a like-for-like comparison** with the 15-run LLM-judge experiment. It has a different repetition count and no `semantic_security` evaluator feedback. Do not present these as equally sampled results.

## What LangSmith taught us

- **Setup:** configure API keys, project name and region-specific endpoint through environment variables.
- **Tracing:** inspect the request, response, run metadata, usage and latency for individual executions.
- **Logs/run details:** understand failures and evaluator reasoning rather than relying only on aggregate scores.
- **Datasets:** maintain a stable set of test examples.
- **Experiments:** run a prompt/application version repeatedly against the dataset.
- **Evaluators:** apply deterministic checks and semantic model-based judgment.
- **Comparison reports:** compare quality, feedback, token use, cost and latency across versions.

## Token and cost analysis

Token consumption is more than a billing metric. It provides signals across five areas:

1. **Prompt efficiency:** measure input tokens and identify oversized prompts, history or retrieved context.
2. **Response efficiency:** measure output tokens and identify unnecessarily lengthy answers.
3. **Cost efficiency:** track cost per request and cost per successful task.
4. **Performance:** relate token volume to time to first token, total latency, tokens/sec and latency percentiles.
5. **Scalability:** model cost at higher request volumes and measure concurrency, RPM/TPM, retries and errors.

Our current export gives aggregate token, cost and latency measurements. It does not provide a reliable input/output split or a definitive application-versus-judge usage allocation. Therefore:
- Prompt-specific token overhead is not isolated.
- Output verbosity was not directly evaluated.
- Average latency was measured, but no load test or throughput benchmark was performed.
- Volume-based cost projections are illustrative extrapolations, not production forecasts.

## Rate-limit lesson

During testing, the Gemini API returned `429 RESOURCE_EXHAUSTED` and reported a free-tier limit of 15 generate-content requests per minute for the model alias shown in the error. This was a request-rate limit, not proof of a token-rate limit. Sequential execution and a request-spacing helper were used to reduce request bursts. Shared quota usage, retries and other provider limits can still cause failures.

The LLM judge adds an extra model call for each judged application output. Deterministic evaluators run locally and do not add a Gemini inference request.

## Next-version instrumentation checklist

- [ ] Capture input and output tokens separately for every model call.
- [ ] Tag calls by component: application, judge, embedding or other.
- [ ] Record model/provider/version, prompt revision and dataset version.
- [ ] Record per-call latency, status, retries and error category.
- [ ] Capture time to first token and tokens/sec where supported.
- [ ] Track P50, P95 and P99 latency by workload category.
- [ ] Calculate cost per request and per successful task using current provider pricing.
- [ ] Run controlled concurrency/load tests.
- [ ] Capture cached input tokens where supported.
- [ ] Consider sampled or high-risk-only LLM judging in production.

## Key takeaway

We moved from exploratory manual tests to repeatable automated checks and semantic judging. The hardened prompt performed better in our sample, but still had weaknesses. LangSmith made the process observable and comparable. Token, cost and latency measurements exposed the operational trade-offs and showed exactly what additional instrumentation is needed before making production-scale claims.

**Important:** these results are from a small learning experiment. They are not a security certification or a guarantee that the hardened prompt is resistant to all prompt-injection attacks.
