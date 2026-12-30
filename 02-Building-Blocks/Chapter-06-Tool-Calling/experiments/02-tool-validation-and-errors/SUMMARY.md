# Experiment 02 – Tool Validation and Error Handling

## 1. Why this experiment is needed

Experiment 01 established the basic tool-calling cycle: Gemini receives the user's request and the available tool schemas, selects one or more tools, and returns structured tool-call requests. The Python application then looks up each requested tool, executes it, sends the result back to Gemini as a `ToolMessage`, and asks the model to continue.

That baseline is useful for learning tool selection, but it leaves important reliability questions:

- What happens if Gemini requests a tool that is not registered?
- What if the tool arguments are malformed or do not match the tool schema?
- What if a required argument is missing or has the wrong type?
- What if a calculator receives an extremely large or unsafe expression?
- What if a user enters an empty query?
- What if an external API times out, returns 404, 403, or 429, or cannot resolve a location?
- Should a provider failure crash the application, or should it be returned as an understandable tool result?
- How do we prevent API keys, stack traces, or internal implementation details from leaking into model-visible errors?
- How can we test these behaviors without depending on live APIs, credentials, or provider availability?

Experiment 02 addresses the validation and error-handling boundary between the model and the tools. It deliberately does not solve every agent reliability problem. In particular, preventing repeated calls and controlling the overall execution budget are reserved for Experiment 03.

## 2. Learning objectives

By completing this experiment, you should be able to:

1. Explain the difference between model tool selection and application-side tool execution.
2. Validate the tool-call envelope before attempting execution.
3. Restrict execution to an explicit allow-list or tool registry.
4. Understand how LangChain `StructuredTool.invoke()` validates tool arguments against a tool's input schema.
5. Return tool results using the matching `tool_call_id`.
6. Distinguish malformed tool requests from failures inside a valid tool.
7. Normalize common HTTP and provider failures into useful, non-sensitive messages.
8. Add input bounds to local tools to reduce accidental or abusive resource consumption.
9. Test tool behavior deterministically with pytest and mocked HTTP responses.
10. Recognize the difference between validation, error handling, and execution control.

## 3. Architecture and execution flow

```text
User question
     |
     v
Gemini receives question + tool schemas
     |
     v
Gemini returns one or more tool-call requests
     |
     v
Application validates each request
     |
     +---- invalid envelope / unknown tool
     |             |
     |             v
     |       return controlled error
     |
     v
Allow-listed tool registry
     |
     v
StructuredTool.invoke(arguments)
     |
     +---- schema / input validation failure
     |             |
     |             v
     |       return controlled error
     |
     v
Tool implementation
     |
     +---- local validation failure
     |
     +---- external API failure
     |
     v
Normalize result / error
     |
     v
ToolMessage(tool_call_id=matching ID)
     |
     v
Gemini continues or returns final answer
```

Gemini does not execute Python code and does not directly invoke the external APIs in this architecture. Gemini proposes a tool call. The Python host owns the registry, validation, execution, credentials, error handling, and the decision about what result is returned to the model.

A single model response can contain multiple tool calls. The application can execute those calls as a batch. This is still one tool-call round, even though it may contain several individual tool invocations. Experiment 03 will make these execution limits explicit.

## 4. What we changed from Experiment 01

Experiment 02 uses the Experiment 01 implementation as its baseline and strengthens the tool boundary. The intent is progressive development: preserve the original flow and improve the validation and error behavior rather than introducing a completely different agent architecture.

### 4.1 Tool-call envelope validation

Before invoking a tool, the application should validate the request envelope:

- The requested tool name must be present.
- The tool name must exist in the registered tool set.
- The arguments must be supplied in the expected object/dictionary form.
- The tool-call ID must be present so the response can be correlated with the model's request.

This is an allow-list boundary. A model-generated tool name must never be treated as permission to import or execute an arbitrary Python function.

### 4.2 Schema validation through LangChain

The dispatcher invokes registered tools using:

```python
result = TOOL_REGISTRY[tool_name].invoke(tool_args)
```

`StructuredTool.invoke()` is important because it runs the tool through LangChain's tool interface and input schema validation.

Do not treat a `StructuredTool` as an ordinary Python function:

```python
# Avoid this for a StructuredTool:
TOOL_REGISTRY[tool_name](**tool_args)

# Use:
TOOL_REGISTRY[tool_name].invoke(tool_args)
```

This also avoids the earlier `StructuredTool object is not callable` error encountered during tool execution.

### 4.3 Controlled tool responses

Expected failures should be represented as controlled tool results instead of terminating the whole conversation with an unhandled exception. The dispatcher should preserve the matching `tool_call_id` when constructing a `ToolMessage`.

The model can then see that the tool failed and decide whether it can answer from other observations or whether it needs clarification. This does not mean the model should be encouraged to retry indefinitely; retry and loop policies belong to execution control.

### 4.4 Error normalization

External integrations can fail in different ways. The application should distinguish, where possible:

- Missing configuration or credentials.
- Invalid request or input.
- Authentication or permission failure.
- Resource not found.
- Rate limit or quota exhaustion.
- Request timeout.
- Network or connection failure.
- Unexpected provider response.

Messages returned to the model should be useful but must not expose secrets, authorization headers, full environment values, or unnecessary stack traces.

### 4.5 Bounded local tools

Local tools also need input validation. A tool does not become safe merely because it runs locally.

The calculator is bounded by input-size and expression-complexity checks, numeric limits, and restricted arithmetic operations. It must reject unsupported syntax rather than evaluating arbitrary Python expressions. Boolean values also need explicit rejection because Python treats `bool` as a subclass of `int`.

The knowledge lookup rejects blank queries. Without that check, an empty string can match every topic in a simple substring-based search.

### 4.6 External integration handling

The external tools have different failure modes:

| Integration | What needs to be handled |
|---|---|
| SerpApi Google Search | Missing API key, timeout, HTTP errors, quota/rate-limit responses |
| Open-Meteo geocoding and weather | No matching location, ambiguous location, timeout, network/provider failure |
| Wikipedia | Search and summary use different API routes; missing article and invalid title must be handled |
| GitHub | Authentication/configuration, invalid repository, HTTP 403/429, rate-limit reset/retry hints |
| Mock weather | Unsupported city should return a clear supported-city response |
| Local knowledge lookup | Blank or unmatched query should return a controlled result |

## 5. Real failures from this learning project

These are not hypothetical examples. They are the integration and execution problems encountered while building and testing this chapter.

### 5.1 Wikipedia: search succeeded but summary failed

**Observed behavior**

A Wikipedia search could return article candidates, but requesting the summary for a result failed with HTTP 404. The search and summary operations were using different REST API routes. Treating them as interchangeable caused the summary request to fail even though search had succeeded.

The agent then attempted alternate titles or additional searches. In the earlier implementation, this could consume multiple tool rounds and eventually reach the execution limit.

**Root cause**

A successful search endpoint does not prove that a separate summary endpoint is correct. The summary endpoint also needs the correct title path and URL encoding.

**Correction**

Keep the search route and summary route separate:

- Search: MediaWiki REST search route (`/w/rest.php/v1/search/page`).
- Summary: Wikimedia REST summary route (`/api/rest_v1/page/summary/{encoded_title}`).

Encode the article title before placing it in the URL. Treat a 404 as a normal not-found result rather than as a reason to perform unlimited alternate searches.

**Learning**

Test each API operation independently. Search success, title mapping, URL construction, and summary retrieval are separate integration behaviors. Keep a regression test for the summary route so a future refactor does not reintroduce the mismatch.

### 5.2 Village weather lookup: Bogdagam Taka

**Observed behavior**

The agent was asked for weather for a small village/locality. It attempted several routes:

1. A Google search request could not run because the SerpApi key was not configured.
2. Wikipedia did not return a relevant page for the location.
3. Open-Meteo geocoding did not return a matching location.
4. Broader searches returned unrelated results.
5. The model requested more tool calls and the conversation eventually reached the five-round execution limit.

A similar location-resolution issue was observed for Bogdagam Taka. These cases demonstrate that a village or locality name may not be indexed consistently by a global geocoder.

**Root cause**

The agent had no reliable coordinate/location match, but the tool chain allowed it to continue exploring broad alternatives. A failed or ambiguous geocoding result should not be treated as evidence that an unrelated result is the requested location.

**Correction and intended behavior**

- Return a clear location-not-found or ambiguous-location result.
- Do not invent coordinates or weather.
- If several candidates are plausible, ask for clarification.
- Ask the user for a nearby well-known town/city and district/state/country.
- Do not repeatedly call an unavailable search integration when its credentials are missing.

**Learning**

A tool should communicate uncertainty explicitly. Better input clarification is preferable to guessing. Experiment 02 makes the individual tool response more useful; Experiment 03 will add agent-level controls to prevent repeated failed attempts and preserve partial results.

### 5.3 GitHub repository search: HTTP 403 rate limit

**Observed behavior**

Gemini selected the GitHub repository-search tool correctly, but GitHub returned HTTP 403 with a rate-limit message. The previous implementation called `raise_for_status()` and the failure surfaced as a generic exception.

**Root cause**

Tool selection and provider execution are different stages. The model can select the correct tool while the provider rejects the request because the applicable API quota has been exhausted.

GitHub has different rate-limit resources and quotas. A 403 response is not always proof of a bad token; response headers and the response body should be inspected to identify the cause.

**Correction and intended behavior**

- Inspect rate-limit response headers such as `X-RateLimit-Remaining`, `X-RateLimit-Reset`, `X-RateLimit-Resource`, and `Retry-After` when present.
- Return a clear rate-limit response and include reset/retry guidance when available.
- Do not immediately retry a request that has exhausted its quota.
- Use a GitHub token when appropriate and store it in an environment variable; never hard-code or print it.
- Keep in mind that authentication increases applicable quotas but does not remove rate limits.

**Learning**

A tool call can be valid while its external execution fails. The application must report provider failures accurately and avoid retrying blindly.

## 6. Testing strategy

The default test suite should be deterministic. Unit tests should not depend on Gemini availability, external network access, API keys, or a provider's current quota.

Use pytest to test local functions and dispatcher behavior. Mock HTTP requests for provider success and failure scenarios. Keep live integration checks separate because they depend on external services.

### 6.1 Validation coverage

| Component | Scenario | Expected result |
|---|---|---|
| Calculator | `25 * 40` | Returns 1000 |
| Calculator | Division by zero | Controlled calculation error |
| Calculator | Unsupported Python syntax | Rejected; no arbitrary code execution |
| Calculator | Boolean arithmetic input | Rejected |
| Calculator | Expression longer than configured limit | Rejected before evaluation |
| Calculator | Excessive AST complexity | Rejected |
| Calculator | Number outside configured range | Rejected with a clear range message |
| Mock weather | Supported city | Returns clearly labeled sample data |
| Mock weather | Unknown city | Returns supported-city guidance |
| Knowledge lookup | Matching query | Returns the matching local entry |
| Knowledge lookup | Blank query | Returns a validation message; must not match all entries |
| Live weather | Known city | Resolves location and returns data when provider is reachable |
| Live weather | Unknown village | Returns not-found or clarification guidance; does not invent weather |
| Live weather | Ambiguous location | Requests disambiguation |
| Wikipedia | Search a known topic | Returns candidate article titles |
| Wikipedia | Summary of returned title | Returns summary or clear not-found result |
| Wikipedia | Invalid title / 404 | Controlled not-found response |
| SerpApi | Missing key | Configuration message; no request is made |
| SerpApi | Timeout / HTTP error / rate limit | Controlled provider error |
| GitHub | Repository search | Results or controlled API error |
| GitHub | 403/429 quota exhaustion | Reports available quota/reset hints; avoids immediate retry |
| GitHub | Invalid repository | Controlled not-found response |
| Dispatcher | Unknown tool name | Rejected before invocation |
| Dispatcher | Arguments are not an object | Rejected before invocation |
| Dispatcher | Missing required argument | Schema-validation error returned as a tool result |
| Dispatcher | Missing tool-call ID | Rejected or handled without invoking the tool |
| Dispatcher | Valid tool call | Invokes only the registered tool and returns matching tool-call ID |

### 6.2 What the tests prove—and what they do not

A passing unit test proves that the tested code path behaves as expected under the test's inputs and mocks. It does not prove:

- That Gemini will always select the correct tool.
- That a provider is currently available.
- That API credentials are valid.
- That the provider will not change its API or rate limits.
- That the agent will stop making repeated calls.
- That the system is production-ready under concurrency or load.

Those require separate integration, evaluation, security, and load tests.

## 7. Running the tests and the Python import-path issue

The Experiment 02 directory is intentionally self-contained. Its current structure is:

```text
02-tool-validation-and-errors/
├── tests/
│   └── test_tools.py
├── tools/
│   ├── __init__.py
│   ├── calculator.py
│   ├── github.py
│   ├── http_errors.py
│   ├── knowledge_lookup.py
│   ├── live_weather.py
│   ├── serp_search.py
│   ├── weather.py
│   └── wikipedia.py
├── main.py
├── main_old.py
├── README.md
├── requirements.txt
└── SUMMARY.md
```

### Why `pytest -q` produced `ModuleNotFoundError: No module named 'tools'`

The test imports tools using package imports:

```python
from tools.calculator import calculate
```

For this import to work, Python must have the Experiment 02 directory (the parent of `tools/`) on `sys.path`.

When invoking the `pytest` console script directly, the import path can differ from the path used when invoking pytest as a Python module. In this setup, `pytest -q` did not make the Experiment 02 directory available as the import root, so collection failed with:

```text
ModuleNotFoundError: No module named 'tools'
```

### The chosen solution

Run pytest as a module from the Experiment 02 directory:

```bash
python -m pytest -q
```

`python -m` starts pytest using the active Python interpreter and places the current working directory on the module search path. Since `tools/` is directly inside the current directory, Python can resolve `tools.calculator`, `tools.github`, and the other package imports.

This lets the test file avoid a manual path mutation such as:

```python
sys.path.insert(0, str(EXPERIMENT_ROOT))
```

It also avoids adding a `conftest.py` solely to alter the import path.

### Recommended commands

Run these commands from inside `02-tool-validation-and-errors`:

```bash
# Activate the virtual environment if it is stored in this directory
source .venv/bin/activate

# Run the test suite
python -m pytest -q

# Show individual test names and outcomes
python -m pytest -v

# Run one test
python -m pytest tests/test_tools.py -k calculator -v
```

On Windows, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

If you intentionally want to run tests from a different working directory, configure the project/test import path explicitly for that execution context. Do not assume that the command launched from the Chapter 06 root has the same import behavior as a command launched inside Experiment 02.

### Importing `main.py` from the test file

The experiment directory name contains hyphens, so it cannot be used as a normal Python package identifier in an import statement. The test uses `importlib.util.spec_from_file_location()` to load `main.py` by file path and gives the loaded module a valid module name such as `experiment02`.

The path should be built from the test file's location:

```python
EXPERIMENT_ROOT = Path(__file__).resolve().parents[1]

spec = importlib.util.spec_from_file_location(
    "experiment02",
    EXPERIMENT_ROOT / "main.py"
)
```

Do not append `02-tool-validation-and-errors` again: `parents[1]` already resolves to the Experiment 02 directory when the test file is at `tests/test_tools.py`.

## 8. Important Python and LangChain lessons

### 8.1 A `StructuredTool` is not a plain function

Use `.invoke(arguments)` for LangChain tools. Calling the object as if it were a normal Python function can produce a `StructuredTool object is not callable` error.

### 8.2 A model response is not always a simple string

LangChain message content can be a string or a list of content blocks. Application code should normalize message content rather than assume that `AIMessage.content` is always a list or always a string.

### 8.3 Tool-call rounds are not the same as tool-call count

One Gemini response may request multiple tools. If three tools are requested in one response, that is one tool-call round but three individual tool invocations. Experiment 03 will track these separately.

### 8.4 A provider error is not necessarily a tool-selection error

Gemini may select the right tool and the provider may still reject the request. Diagnose model selection, dispatcher validation, tool implementation, and provider response as separate layers.

### 8.5 Error handling is not retry policy

Returning a controlled rate-limit error is useful, but it does not itself prevent Gemini from asking for the same call again. Retry limits, repeated-call detection, total-call budgets, and execution deadlines belong to the agent loop.

## 9. What was achieved

At the end of Experiment 02, the implementation and learning outcomes are:

- The Experiment 01 tool-calling flow has been retained as the baseline.
- Tool requests are checked before dispatch and execution is restricted to registered tools.
- LangChain's `.invoke()` path is used so tool schemas validate arguments.
- Expected validation and provider failures can be returned as controlled tool results rather than escaping as unhandled exceptions.
- Local tools have stronger input boundaries.
- External integrations have clearer handling for common network, HTTP, configuration, and quota failures.
- The earlier Wikipedia endpoint mismatch is retained as a regression concern.
- Village geocoding failures are treated as uncertainty, not as permission to guess.
- GitHub rate-limit behavior is surfaced as a provider execution problem.
- A pytest suite covers tool behavior and error scenarios without requiring live API calls for every test.
- The Python import-path issue was understood and the chosen test command is `python -m pytest -q` from the Experiment 02 directory.

The practical achievement is not simply that more tests pass. It is that the application has a clearer boundary between untrusted model-generated requests, validated tool inputs, controlled tool execution, and provider failures.

## 10. Remaining limitations

Experiment 02 intentionally does not implement the full execution-control layer:

- The basic five-round loop from Experiment 01 remains.
- There is no independent maximum for total individual tool calls.
- There is no wall-clock execution deadline for the whole user turn.
- Repeated identical or semantically equivalent tool calls are not comprehensively prevented.
- Partial results are not guaranteed to be summarized if the round limit is reached.
- A tool-free finalization call is not yet guaranteed when execution stops at a limit.
- There is no comprehensive per-turn metrics object for rounds, calls, failures, elapsed time, and termination reason.

These are the focus of Experiment 03.

## 11. Handoff to Experiment 03

Experiment 02 improves the reliability of each individual tool request and tool execution. Experiment 03 will improve the reliability of the entire agent turn.

The progression is:

- Experiment 01: Can the model select tools and can the application execute them?
- Experiment 02: Can the application validate tool requests and handle tool/provider failures safely?
- Experiment 03: Can the agent control how long it runs, avoid wasteful repetition, preserve useful observations, and finish with a meaningful answer?

A validated tool call can still be repeated indefinitely. A normalized error can still be requested again. Execution control is therefore the next layer, not a replacement for the validation work completed here.
