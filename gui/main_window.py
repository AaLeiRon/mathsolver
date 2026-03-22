from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QTabWidget
)

from gui.input_widget import MathInputWidget
from gui.solution_panel import SolutionPanel
from gui.proof_panel import ProofPanel
from gui.graph_panel import GraphPanel
from gui.symbol_toolbar import SymbolToolbar


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Math Solver")
        self.setMinimumSize(1200, 750)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)

        self.symbol_toolbar = SymbolToolbar()
        main_layout.addWidget(self.symbol_toolbar, 1)

        right_container = QWidget()
        right_layout = QVBoxLayout(right_container)
        main_layout.addWidget(right_container, 4)

        self.input_widget = MathInputWidget()
        right_layout.addWidget(self.input_widget)

        self.tabs = QTabWidget()
        right_layout.addWidget(self.tabs)

        self.solution_panel = SolutionPanel()
        self.proof_panel = ProofPanel()
        self.graph_panel = GraphPanel()

        self.tabs.addTab(self.solution_panel, "Lösen")
        self.tabs.addTab(self.proof_panel, "Beweisen")
        self.tabs.addTab(self.graph_panel, "Graph / Kurvendiskussion")

        self.input_widget.solve_requested.connect(self.handle_solve)
        self.symbol_toolbar.symbol_selected.connect(self.input_widget.insert_symbol)

    def handle_solve(self, expression: str):
        self.solution_panel.display_result(expression)
        self.graph_panel.set_expression(expression)
        self.tabs.setCurrentWidget(self.solution_panel)