from sympy.core.relational import Relational


class EquationClassifier:
    @staticmethod
    def classify(expr) -> str:
        if isinstance(expr, Relational):
            return "equation"
        return "expression"