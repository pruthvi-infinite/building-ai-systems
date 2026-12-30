"""A restricted calculator tool; deliberately avoids eval()."""
import ast
import operator
from langchain_core.tools import tool

_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def _safe_calculate(node):
    if isinstance(node, ast.Expression):
        return _safe_calculate(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _OPERATORS:
        left = _safe_calculate(node.left)
        right = _safe_calculate(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 10:
            raise ValueError("Exponent magnitude is limited to 10.")
        result = _OPERATORS[type(node.op)](left, right)
        if abs(result) > 1e100:
            raise ValueError("Result is too large.")
        return result
    if isinstance(node, ast.UnaryOp) and type(node.op) in _OPERATORS:
        return _OPERATORS[type(node.op)](_safe_calculate(node.operand))
    raise ValueError("Only basic arithmetic operators and numeric values are allowed.")


@tool
def calculate(expression: str) -> str:
    """Evaluate a basic arithmetic expression such as '(25 * 40) + 10'.

    Args:
        expression: Arithmetic expression using numbers and +, -, *, /, //, %, **.
    """
    try:
        parsed = ast.parse(expression, mode="eval")
        result = _safe_calculate(parsed)
        return f"{expression} = {result}"
    except (SyntaxError, ZeroDivisionError, ValueError, OverflowError) as exc:
        return f"Calculation could not be completed: {exc}"
