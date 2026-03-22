from PySide6.QtWidgets import QWidget, QVBoxLayout, QTextEdit

from core.parser import ExpressionParser
from core.solver import EquationSolver
from core.formatter import ResultFormatter


class SolutionPanel(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        self.output = QTextEdit()
        self.output.setReadOnly(True)

        layout.addWidget(self.output)

    def display_result(self, expression: str):
        self.output.clear()

        try:
            parsed = ExpressionParser.parse(expression)
            result = EquationSolver.solve_expression(parsed)
            formatted = ResultFormatter.format_result(result)
            self.output.setPlainText(f"Eingabe: {expression}\n\n{formatted}")

        except ValueError as exc:
            self.output.setPlainText(
                f"Eingabe: {expression}\n\nFehler:\n{exc}"
            )
        except Exception as exc:
            self.output.setPlainText(
                f"Eingabe: {expression}\n\nUnerwarteter Fehler:\n{exc}"
            )