"""A bounded arithmetic calculator. It never uses eval()."""
import ast
import math
import operator
from langchain_core.tools import tool

MAX_EXPRESSION_LENGTH = 200
MAX_AST_NODES = 40
MAX_ABS_NUMBER = 10**12
MAX_RESULT_MAGNITUDE = 1e100
MAX_EXPONENT = 10
_OPERATORS = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
    ast.Div: operator.truediv, ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod, ast.Pow: operator.pow,
    ast.USub: operator.neg, ast.UAdd: operator.pos,
}

def _safe_calculate(node):
    if isinstance(node, ast.Expression):
        return _safe_calculate(node.body)
    if isinstance(node, ast.Constant):
        # bool is a subclass of int in Python; explicitly reject it.
        if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
            raise ValueError("Only numeric constants are allowed.")
        if not math.isfinite(float(node.value)) or abs(node.value) > MAX_ABS_NUMBER:
            raise ValueError("Input number is outside the allowed range.")
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _OPERATORS:
        left, right = _safe_calculate(node.left), _safe_calculate(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > MAX_EXPONENT:
            raise ValueError(f"Exponent magnitude is limited to {MAX_EXPONENT}.")
        if isinstance(node.op, ast.Mult) and abs(left) > MAX_ABS_NUMBER and abs(right) > MAX_ABS_NUMBER:
            raise ValueError("Multiplication operands are too large.")
        result = _OPERATORS[type(node.op)](left, right)
        if not math.isfinite(float(result)) or abs(result) > MAX_RESULT_MAGNITUDE:
            raise ValueError("Result is too large or not finite.")
        return result
    if isinstance(node, ast.UnaryOp) and type(node.op) in _OPERATORS:
        return _OPERATORS[type(node.op)](_safe_calculate(node.operand))
    raise ValueError("Only basic arithmetic operators and numeric values are allowed.")

@tool
def calculate(expression: str) -> str:
    """Evaluate basic arithmetic: +, -, *, /, //, %, ** and parentheses.

    Args:
        expression: A short arithmetic expression, e.g. '(25 * 40) + 10'.
    """
    if not isinstance(expression, str) or not expression.strip():
        return "Calculation could not be completed: expression cannot be empty."
    if len(expression) > MAX_EXPRESSION_LENGTH:
        return f"Calculation could not be completed: expression exceeds {MAX_EXPRESSION_LENGTH} characters."
    try:
        parsed = ast.parse(expression, mode="eval")
        if sum(1 for _ in ast.walk(parsed)) > MAX_AST_NODES:
            raise ValueError(f"Expression is too complex (maximum {MAX_AST_NODES} syntax nodes).")
        result = _safe_calculate(parsed)
        return f"{expression} = {result}"
    except (SyntaxError, ZeroDivisionError, ValueError, OverflowError) as exc:
        return f"Calculation could not be completed: {exc}"
