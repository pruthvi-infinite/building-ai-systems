# Experiment 01 – Register Multiple Local and External Tools

Extend the root baseline from three local tools to the full tool catalog.
Import the external integrations, add them to `TOOL_REGISTRY`, and bind all schemas
using `model.bind_tools(ALL_TOOLS)`. The tool execution loop remains intentionally simple.

**Tools:** calculator, mock weather, knowledge lookup, SerpApi, Open-Meteo, Wikipedia
search/summary, GitHub repository search and issue lookup.

**Run from Chapter 06 root:**
```bash
python experiments/01-multiple-tools/main.py
```

**Try:** calculate 33*55; compare mock and live weather in Hyderabad; search for a
GitHub repository and its documentation.

**Learning:** One Gemini response may contain multiple tool calls. Each call is executed
separately, but all calls in that response belong to one tool-call round.
