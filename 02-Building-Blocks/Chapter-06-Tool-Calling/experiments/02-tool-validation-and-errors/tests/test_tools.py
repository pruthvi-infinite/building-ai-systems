import os
import pytest
import sys
import importlib.util

from pathlib import Path
from unittest.mock import Mock
from langchain_core.messages import ToolMessage

# Resolve Experiment 02 directory and add it to Python path
EXPERIMENT_ROOT = Path(__file__).resolve().parents[1]
#sys.path.insert(0, str(EXPERIMENT_ROOT))

# Import tools
from tools.calculator import calculate
from tools.knowledge_lookup import search_knowledge
from tools.serp_search import search_google
from tools.github import search_github_repositories
from tools.live_weather import get_live_weather
from tools.wikipedia import search_wikipedia, get_wikipedia_summary

# Import Experiment 02 main.py
spec = importlib.util.spec_from_file_location(
    "experiment02",
    EXPERIMENT_ROOT / "main.py"
)

experiment02 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(experiment02)

_validate_tool_call = experiment02._validate_tool_call
execute_tool_call = experiment02.execute_tool_call



def test_calculator_basic():
    assert "1000" in calculate.invoke({"expression": "25 * 40"})

def test_calculator_divide_by_zero():
    assert "could not be completed" in calculate.invoke({"expression": "10 / 0"}).lower()

def test_calculator_rejects_bool_and_code():
    assert "could not be completed" in calculate.invoke({"expression": "True + 1"})
    assert "could not be completed" in calculate.invoke({"expression": "__import__('os').system('whoami')"})

def test_calculator_bounds():
    assert "exceeds" in calculate.invoke({"expression": "1" * 201})
    assert "outside the allowed range" in calculate.invoke({"expression": "999999999999999999999999999999 + 1"}).lower()
    #assert "too large" in calculate.invoke({"expression": "999999999999999999999999 + 1"})

def test_knowledge_empty_query_does_not_return_all_entries():
    result = search_knowledge.invoke({"query": "   "})
    assert "cannot be empty" in result
    assert "tool calling:" not in result

def test_serpapi_missing_key(monkeypatch):
    monkeypatch.delenv("SERP_API_KEY", raising=False)
    monkeypatch.delenv("SERPAPI_API_KEY", raising=False)
    result = search_google.invoke({"query": "test"})
    assert "not configured" in result

def test_tool_call_rejects_unknown_tool():
    result = execute_tool_call({"name": "delete_everything", "args": {}, "id": "call-1"})
    assert isinstance(result, ToolMessage)
    assert "not an approved tool" in result.content

def test_tool_call_rejects_non_object_args():
    result = execute_tool_call({"name": "calculate", "args": "25*40", "id": "call-2"})
    assert "must be a JSON object" in result.content

def test_tool_call_rejects_missing_id():
    result = execute_tool_call({"name": "calculate", "args": {"expression": "1+1"}})
    assert "Tool call ID is missing" in result.content

def test_tool_call_schema_validation():
    result = execute_tool_call({"name": "calculate", "args": {}, "id": "call-3"})
    assert "error" in result.content.lower() or "required" in result.content.lower()

def test_github_rate_limit_message(monkeypatch):
    import tools.github as gh
    response = Mock(); response.status_code = 403
    response.headers = {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "1900000000"}
    error = __import__("requests").exceptions.HTTPError(response=response)
    monkeypatch.setattr(gh, "_get", Mock(side_effect=error))
    result = search_github_repositories.invoke({"query": "learn ai"})
    assert "rate limit" in result.lower()
    assert "1900000000" in result

def test_wikipedia_empty_query():
    assert "provide" in search_wikipedia.invoke({"query": " "}).lower()
    assert "provide" in get_wikipedia_summary.invoke({"title": " "}).lower()

def test_weather_empty_query():
    assert "cannot be empty" in get_live_weather.invoke({"city": " "}).lower()
