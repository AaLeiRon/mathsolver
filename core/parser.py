from sympy import (
    Eq, sympify, pi, E, I, oo,
    sin, cos, tan, asin, acos, atan,
    log, exp, sqrt, Abs
)
from sympy.core.sympify import SympifyError


class ExpressionParser:
    LOCAL_DICT = {
        "pi": pi,
        "E": E,
        "I": I,
        "oo": oo,
        "sin": sin,
        "cos": cos,
        "tan": tan,
        "asin": asin,
        "acos": acos,
        "atan": atan,
        "log": log,
        "ln": log,
        "exp": exp,
        "sqrt": sqrt,
        "abs": Abs,
    }

    SYMBOL_REPLACEMENTS = {
        "π": "pi",
        "√": "sqrt",
        "^": "**",
        "≤": "<=",
        "≥": ">=",
        "≠": "!=",
        "∞": "oo",
        "−": "-",
        "×": "*",
        "÷": "/",
    }

    @staticmethod
    def normalize_input(text: str) -> str:
        text = text.strip()

        for old, new in ExpressionParser.SYMBOL_REPLACEMENTS.items():
            text = text.replace(old, new)

        return text

    @staticmethod
    def parse(text: str):
        normalized = ExpressionParser.normalize_input(text)

        try:
            if "=" in normalized and "==" not in normalized and "!=" not in normalized and "<=" not in normalized and ">=" not in normalized:
                left, right = normalized.split("=", 1)
                left_expr = sympify(left.strip(), locals=ExpressionParser.LOCAL_DICT)
                right_expr = sympify(right.strip(), locals=ExpressionParser.LOCAL_DICT)
                return Eq(left_expr, right_expr)

            return sympify(normalized, locals=ExpressionParser.LOCAL_DICT)

        except SympifyError as exc:
            raise ValueError(f"Ungültige mathematische Eingabe: {text}") from exc
        except Exception as exc:
            raise ValueError(f"Fehler beim Parsen der Eingabe: {text}") from exc