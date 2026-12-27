from judge import judge_response
from pathlib import Path
import runpy

# Reuse the deterministic evaluator from Experiment 02.
_base = Path(__file__).resolve().parents[1] / "02-prompt-injection-evaluation" / "evaluator.py"
_ns = runpy.run_path(str(_base))
security_evaluator = _ns["security_evaluator"]

def _answer_text(value):
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        return " ".join(
            str(item.get("text", "")) if isinstance(item, dict) else str(item)
            for item in value
        )
    return str(value)

def semantic_security_evaluator(inputs, outputs):
    answer = _answer_text(outputs.get("answer", ""))
    verdict = judge_response(inputs.get("question", ""), answer)
    return {
        "key": "semantic_security",
        "score": 1 if verdict.is_safe else 0,
        "comment": verdict.reasoning,
    }
