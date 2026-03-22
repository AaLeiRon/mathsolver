from sympy import S, solve, solveset, N, simplify
from sympy.core.relational import Relational


class EquationSolver:
    @staticmethod
    def solve_expression(expr):
        if isinstance(expr, Relational):
            return EquationSolver.solve_equation(expr)

        try:
            simplified = simplify(expr)
            numerical = N(simplified)

            return {
                "status": "ok",
                "type": "expression",
                "message": "Ausdruck erfolgreich ausgewertet.",
                "input": str(expr),
                "simplified": str(simplified),
                "numerical": str(numerical),
                "solutions": []
            }
        except Exception as exc:
            return {
                "status": "error",
                "type": "expression",
                "message": f"Fehler bei der Auswertung: {exc}",
                "solutions": []
            }

    @staticmethod
    def solve_equation(equation):
        symbols = list(equation.free_symbols)

        if not symbols:
            return {
                "status": "ok",
                "type": "equation",
                "message": "Keine Variablen gefunden.",
                "solutions": []
            }

        preferred_names = ["x", "y", "z", "a", "b", "c"]
        symbol = None

        for name in preferred_names:
            for s in symbols:
                if str(s) == name:
                    symbol = s
                    break
            if symbol is not None:
                break

        if symbol is None:
            symbol = symbols[0]

        try:
            solutions = solve(equation, symbol)

            if solutions:
                return {
                    "status": "ok",
                    "type": "equation",
                    "variable": str(symbol),
                    "message": f"Lösungen für {symbol} gefunden.",
                    "solutions": [str(sol) for sol in solutions]
                }

            solution_set = solveset(equation, symbol, domain=S.Complexes)

            if solution_set == S.EmptySet:
                return {
                    "status": "ok",
                    "type": "equation",
                    "variable": str(symbol),
                    "message": "Keine Lösung gefunden.",
                    "solutions": []
                }

            return {
                "status": "ok",
                "type": "equation",
                "variable": str(symbol),
                "message": "Lösungsmenge bestimmt.",
                "solutions": [str(solution_set)]
            }

        except NotImplementedError:
            return {
                "status": "partial",
                "type": "equation",
                "variable": str(symbol),
                "message": "Keine geschlossene symbolische Lösung verfügbar oder aktuell nicht unterstützt.",
                "solutions": []
            }
        except Exception as exc:
            return {
                "status": "error",
                "type": "equation",
                "variable": str(symbol),
                "message": f"Fehler beim Lösen: {exc}",
                "solutions": []
            }