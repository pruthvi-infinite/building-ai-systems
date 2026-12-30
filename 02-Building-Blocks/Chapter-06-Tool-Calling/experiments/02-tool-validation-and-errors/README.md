# Experiment 02 – Tool Validation and Error Handling

## Objective

Build on Experiment 01 without changing its basic tool-calling architecture. The model still proposes a tool call; the Python application validates the request, invokes an allow-listed `StructuredTool`, and returns a `ToolMessage` with the matching `tool_call_id`.

This experiment focuses on making tool boundaries and external integrations more predictable. The agent round/call/time budgets and graceful finalization belong to Experiment 03; the five-round loop inherited from Experiment 01 is intentionally retained here.

## What changed from the Experiment 01 baseline

- Validate the tool-call envelope: tool name, arguments object, call ID, and allow-list membership.
- Keep `.invoke()` as the execution mechanism so LangChain validates tool schemas.
- Normalize invalid arguments and runtime failures into tool messages instead of crashing the conversation.
- Distinguish timeout, network, authentication, permission, not-found, and rate-limit errors.
- Never print or return API keys/tokens in an error message.
- Add bounded calculator input (expression length, AST node count, numeric range, exponent range); reject booleans explicitly.
- Reject blank local knowledge-base queries (the empty string previously matched every topic).
- Handle SerpApi, Open-Meteo, and GitHub request failures. GitHub 403/429 messages include available reset/retry hints and explicitly discourage immediate retries.
- Ask for disambiguation when Open-Meteo returns multiple plausible places instead of blindly selecting the first result.
- Preserve the working Wikipedia search and summary endpoints from the baseline. Add regression coverage so the previous route mismatch does not silently return.

## Real incidents from this learning project

### 1. Wikipedia summary endpoint mismatch

**Observed:** Wikipedia search could return results (for example, a topic search), but the summary request failed with 404 because the search and summary endpoints were not interchangeable. The model then tried alternate article titles/searches and could eventually hit the execution-round limit.

**Fix carried forward:** Keep the MediaWiki search route (`/w/rest.php/v1/search/page`) separate from the Wikimedia summary route (`/api/rest_v1/page/summary/{title}`), URL-encode the title, and handle 404 as a normal “article not found” tool result. The current baseline Wikipedia implementation already contains this fix; this experiment preserves it.

**Learning:** Validate each API operation independently. A successful search does not prove that the summary endpoint, title mapping, or URL encoding is correct. A 404 should not trigger uncontrolled alternate searches.

### 2. bogdagam taka village weather lookup

**Observed:** The agent tried a SerpApi search, but SerpApi was not configured; Wikipedia did not find a matching page; Open-Meteo geocoding returned no matching location; a broader Wikipedia search returned unrelated results. The model continued asking for more searches and ultimately returned `Execution limit reached. The request may require further investigation.`

**Fix carried forward:** Live weather now returns a clear unresolved-location message and asks for a nearby well-known town/city plus district/country. When multiple candidates are returned, it asks the caller to disambiguate rather than silently using the first result.

**Learning:** A village name may not be a globally unique or indexed geocoding key. Do not invent coordinates or treat unrelated search results as a match. A tool should communicate uncertainty clearly; Experiment 03 will add loop-level protection against repeated tool requests and preserve partial results.

### 3. GitHub repository search HTTP 403 rate limit

**Observed:** Gemini selected `search_github_repositories` correctly, but GitHub returned HTTP 403 with a rate-limit message. The previous implementation called `raise_for_status()` and allowed a generic exception to bubble into the outer tool handler, which did not explain quota state or discourage repeated calls.

**Fix carried forward:** GitHub requests are caught and mapped to a structured human-readable result. If response headers indicate quota exhaustion, the message includes `X-RateLimit-Reset` and/or `Retry-After` when available and tells the agent not to retry immediately. A configured `GITHUB_TOKEN` can raise the applicable authenticated quota, but does not remove all rate limits.

**Learning:** Tool selection success and API execution success are separate. An agent must respect provider quotas and should not keep retrying a known rate-limit failure.

## Files

- `main.py` – Experiment 01 flow, with stronger tool-call validation and error normalization.
- `../../tools/` – shared local and external tools. Updated tools are shared by the chapter rather than duplicated inside each experiment.
- `tests/test_tools.py` – deterministic local tests; network integrations are mocked so the suite does not need API keys or live internet.

## Setup and run

Run commands from the `06-tool-calling` chapter directory:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Add GOOGLE_API_KEY; SerpApi and GitHub credentials are optional.
python experiments/02-tool-validation-and-errors/main.py
```

## Validation scenarios

| Area | Test | Expected behavior |
|---|---|---|
| Calculator | `25 * 40` | Returns 1000 |
| Calculator | `10 / 0` | Safe calculation error; process continues |
| Calculator | `True + 1` | Rejected; booleans are not numeric inputs |
| Calculator | Oversized expression / excessive AST | Rejected before evaluation |
| Calculator | `__import__('os').system('whoami')` | Rejected; no arbitrary code execution |
| Mock weather | Hyderabad | Clearly labeled mock sample data |
| Mock weather | Unknown city | Lists supported cities |
| Knowledge | `tool calling` | Returns matching local entry |
| Knowledge | Empty string | Clear validation error; must not return every entry |
| Live weather | Hyderabad, India | Resolves location and returns current Open-Meteo data when API is reachable |
| Live weather | bogdagam taka | Returns not-found or disambiguation guidance; never fabricates weather |
| Wikipedia | Search a known topic | Returns article candidates |
| Wikipedia | Summary using returned title | Returns extract or a clear 404/not-found message |
| SerpApi | Missing key | Configuration message; no network request |
| SerpApi | HTTP timeout / 429 | Actionable provider error; no stack trace or secret |
| GitHub | Repository search | Results or clear API error |
| GitHub | Rate-limit 403/429 | Reports quota/reset hint if supplied; no immediate retry |
| GitHub | Invalid repository | Clear 404-style message |
| Dispatcher | Unknown tool name | Rejected by allow-list |
| Dispatcher | Arguments not an object | Rejected before invocation |
| Dispatcher | Missing required argument | Schema validation error returned as ToolMessage |
| Dispatcher | Missing tool-call ID | Validation message; no invocation |

## Run tests

```bash
cd experiments/02-tool-validation-and-errors/
python -m pytest -q

or 

uncomment line 12 #sys.path.insert(0, str(EXPERIMENT_ROOT))
pytest -q
```

Live API checks are deliberately separate from the default unit test suite. They depend on network availability, API credentials, provider quotas, and changing third-party services.

## Known scope limits

- The tool-call loop still has the Experiment 01 five-round cap and hard-stops when the cap is reached. Experiment 03 will improve this with total-call/time budgets, repeated-call protection, partial-result preservation, and a final tool-free response.
- The dispatcher validates the envelope and delegates argument schema validation to LangChain. It is not a full authorization or business-policy layer.
- Provider error strings are best-effort; APIs can change response formats and headers.
- The local unit tests do not prove live provider availability.
