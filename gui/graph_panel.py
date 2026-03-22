from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QTextEdit
)

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

from core.plotter import FunctionPlotter
from core.curve_analysis import CurveAnalyzer
from core.parser import ExpressionParser


class GraphPanel(QWidget):
    def __init__(self):
        super().__init__()

        self.current_expression = ""
        self.last_analysis = None

        layout = QVBoxLayout(self)

        top_row = QHBoxLayout()

        self.function_input = QLineEdit()
        self.function_input.setPlaceholderText("z.B. x^3 - 3*x")
        top_row.addWidget(QLabel("Funktion f(x):"))
        top_row.addWidget(self.function_input)

        self.plot_button = QPushButton("Zeichnen")
        self.analyze_button = QPushButton("Kurvendiskussion")
        top_row.addWidget(self.plot_button)
        top_row.addWidget(self.analyze_button)

        layout.addLayout(top_row)

        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas, 3)

        self.analysis_output = QTextEdit()
        self.analysis_output.setReadOnly(True)
        layout.addWidget(self.analysis_output, 2)

        self.plot_button.clicked.connect(self.plot_function)
        self.analyze_button.clicked.connect(self.run_analysis)

    def set_expression(self, expression: str):
        self.current_expression = expression
        self.function_input.setText(expression)

    def _draw_base_plot(self, expression: str):
        normalized = ExpressionParser.normalize_input(expression)
        plot_data = FunctionPlotter.generate_plot_data(normalized)

        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.plot(plot_data["x_values"], plot_data["y_values"])
        ax.set_title(f"f(x) = {plot_data['expression']}")
        ax.set_xlabel("x")
        ax.set_ylabel("f(x)")
        ax.axhline(0)
        ax.axvline(0)
        ax.grid(True)

        return ax, plot_data

    def _mark_analysis_points(self, ax, analysis: dict):
        # Nullstellen
        for z in analysis.get("zeros", []):
            try:
                zx = float(z.evalf())
                ax.scatter([zx], [0], marker="o")
                ax.annotate(f"N({round(zx, 3)}, 0)", (zx, 0))
            except Exception:
                pass

        # Extrempunkte
        for p in analysis.get("critical_points_detailed", []):
            try:
                px = float(p["x"].evalf())
                py = float(p["y"])
                ax.scatter([px], [py], marker="o")
                ax.annotate(f"{p['type']} ({round(px, 3)}, {round(py, 3)})", (px, py))
            except Exception:
                pass

        # Wendepunkte
        for p in analysis.get("inflection_points_detailed", []):
            try:
                px = float(p["x"].evalf())
                py = float(p["y"])
                ax.scatter([px], [py], marker="o")
                ax.annotate(f"W ({round(px, 3)}, {round(py, 3)})", (px, py))
            except Exception:
                pass

        # y-Achsenabschnitt
        y_intercept = analysis.get("y_intercept")
        if y_intercept is not None:
            try:
                py = float(y_intercept)
                ax.scatter([0], [py], marker="o")
                ax.annotate(f"(0, {round(py, 3)})", (0, py))
            except Exception:
                pass

    def plot_function(self):
        expression = self.function_input.text().strip()

        if not expression:
            self.analysis_output.setPlainText("Bitte eine Funktion eingeben.")
            return

        try:
            ax, _ = self._draw_base_plot(expression)

            if self.last_analysis is not None:
                self._mark_analysis_points(ax, self.last_analysis)

            self.canvas.draw()
            self.analysis_output.setPlainText("Graph erfolgreich gezeichnet.")

        except Exception as exc:
            self.analysis_output.setPlainText(f"Fehler beim Zeichnen:\n{exc}")

    def run_analysis(self):
        expression = self.function_input.text().strip()

        if not expression:
            self.analysis_output.setPlainText("Bitte eine Funktion eingeben.")
            return

        try:
            normalized = ExpressionParser.normalize_input(expression)
            analysis = CurveAnalyzer.analyze(normalized)
            self.last_analysis = analysis

            formatted = CurveAnalyzer.format_analysis(analysis)
            self.analysis_output.setPlainText(formatted)

            ax, _ = self._draw_base_plot(expression)
            self._mark_analysis_points(ax, analysis)
            self.canvas.draw()

        except Exception as exc:
            self.analysis_output.setPlainText(f"Fehler bei der Kurvendiskussion:\n{exc}")