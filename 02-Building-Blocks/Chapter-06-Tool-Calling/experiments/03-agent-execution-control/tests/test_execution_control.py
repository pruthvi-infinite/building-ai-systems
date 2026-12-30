from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

import importlib.util
from pathlib import Path

EXPERIMENT_ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "experiment03",
    EXPERIMENT_ROOT / "main.py",
)
experiment03 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(experiment03)


class FakeTool:
    def __init__(self, result="ok"):
        self.result = result
        self.calls = 0

    def invoke(self, args):
        self.calls += 1
        return self.result


class FakeModel:
    """Fake base model that returns queued responses and records message history."""
    def __init__(self, responses):
        self.responses = list(responses)
        self.invocations = []
        self.bound_tools = None

    def bind_tools(self, tools):
        self.bound_tools = tools
        return self

    def invoke(self, messages):
        self.invocations.append(list(messages))
        if not self.responses:
            return AIMessage(content="Final answer")
        return self.responses.pop(0)


def tool_call(name="calculate", args=None, call_id="call-1"):
    return {"name": name, "args": args or {"expression": "2+2"}, "id": call_id}


def test_call_signature_is_stable():
    first = tool_call(args={"b": 2, "a": 1})
    second = tool_call(args={"a": 1, "b": 2}, call_id="call-2")
    assert experiment03.call_signature(first) == experiment03.call_signature(second)


def test_rejects_unknown_tool():
    _, _, error = experiment03.validate_tool_call(
        tool_call(name="not_registered", args={})
    )
    assert "not registered" in error


def test_execute_tool_call_uses_registered_tool(monkeypatch):
    fake_tool = FakeTool("42")
    monkeypatch.setattr(experiment03, "TOOL_REGISTRY", {"calculate": fake_tool})
    result = experiment03.execute_tool_call(tool_call())
    assert isinstance(result, ToolMessage)
    assert result.content == "42"
    assert result.tool_call_id == "call-1"
    assert fake_tool.calls == 1


def test_total_call_limit_closes_unexecuted_calls_and_finalizes(monkeypatch):
    fake_tool = FakeTool("weather result")
    monkeypatch.setattr(experiment03, "TOOL_REGISTRY", {"calculate": fake_tool})
    monkeypatch.setattr(experiment03, "TOOLS", [])

    response = AIMessage(
        content="",
        tool_calls=[
            tool_call(call_id="one"),
            tool_call(call_id="two"),
            tool_call(call_id="three"),
        ],
    )
    model = FakeModel([response])
    finalizer = Mock(return_value="Partial answer from first two observations.")

    result = experiment03.answer_question(
        model,
        "Do three calculations",
        max_tool_rounds=5,
        max_total_tool_calls=2,
        max_execution_seconds=30,
        finalizer=finalizer,
        verbose=False,
    )

    assert result["metrics"]["total_tool_calls"] == 2
    assert result["metrics"]["termination_reason"] == "total_tool_call_limit"
    assert result["metrics"]["finalization_calls"] == 1
    assert result["answer"].startswith("Partial answer")
    assert fake_tool.calls == 2
    # Assistant requested three calls; history contains one ToolMessage per ID.
    history = model.invocations[0]
    tool_messages = [m for m in history if isinstance(m, ToolMessage)]
    assert tool_messages == []  # finalizer receives the updated history; see below
    finalizer_args = finalizer.call_args.args
    final_history = finalizer_args[1]
    returned_ids = {m.tool_call_id for m in final_history if isinstance(m, ToolMessage)}
    assert returned_ids == {"one", "two", "three"}


def test_repeated_identical_call_is_blocked(monkeypatch):
    fake_tool = FakeTool("first result")
    monkeypatch.setattr(experiment03, "TOOL_REGISTRY", {"calculate": fake_tool})
    monkeypatch.setattr(experiment03, "TOOLS", [])

    first_round = AIMessage(content="", tool_calls=[tool_call(call_id="one")])
    second_round = AIMessage(content="", tool_calls=[tool_call(call_id="two")])
    final_round = AIMessage(content="Completed without another tool.")
    model = FakeModel([first_round, second_round, final_round])

    result = experiment03.answer_question(
        model, "Calculate this", max_tool_rounds=5,
        max_total_tool_calls=5, max_execution_seconds=30, verbose=False
    )

    assert fake_tool.calls == 1
    assert result["metrics"]["total_tool_calls"] == 1
    assert result["metrics"]["failed_calls"] == 1
    assert result["metrics"]["termination_reason"] == "model_completed"


def test_round_limit_triggers_finalizer(monkeypatch):
    monkeypatch.setattr(experiment03, "TOOLS", [])
    first = AIMessage(content="", tool_calls=[tool_call(call_id="one")])
    second = AIMessage(content="", tool_calls=[tool_call(call_id="two")])
    model = FakeModel([first, second])
    finalizer = Mock(return_value="Finalized from partial observations.")

    result = experiment03.answer_question(
        model, "Do a multi-step task",
        max_tool_rounds=1, max_total_tool_calls=10,
        max_execution_seconds=30, finalizer=finalizer, verbose=False
    )

    assert result["metrics"]["tool_rounds"] == 1
    assert result["metrics"]["termination_reason"] == "tool_round_limit"
    assert result["metrics"]["finalization_calls"] == 1
    assert result["answer"] == "Finalized from partial observations."


def test_normal_model_completion_does_not_finalize(monkeypatch):
    monkeypatch.setattr(experiment03, "TOOLS", [])
    model = FakeModel([AIMessage(content="Normal answer")])
    finalizer = Mock()

    result = experiment03.answer_question(
        model, "Hello", finalizer=finalizer, verbose=False
    )

    assert result["answer"] == "Normal answer"
    assert result["metrics"]["termination_reason"] == "model_completed"
    assert result["metrics"]["finalization_calls"] == 0
    finalizer.assert_not_called()
