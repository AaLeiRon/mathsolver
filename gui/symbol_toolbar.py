from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QGridLayout, QPushButton, QLabel, QGroupBox
)
from PySide6.QtCore import Signal


class SymbolToolbar(QWidget):
    symbol_selected = Signal(str)

    def __init__(self):
        super().__init__()

        main_layout = QVBoxLayout(self)

        title = QLabel("Mathematische Symbole")
        main_layout.addWidget(title)

        self.add_symbol_group(
            main_layout,
            "Konstanten / Variablen",
            [
                ("π", "pi"),
                ("e", "E"),
                ("i", "I"),
                ("∞", "oo"),
                ("x", "x"),
                ("y", "y"),
                ("z", "z"),
                ("α", "alpha"),
                ("β", "beta"),
                ("γ", "gamma"),
                ("δ", "delta"),
                ("θ", "theta"),
                ("λ", "lambda"),
                ("μ", "mu"),
                ("σ", "sigma"),
                ("ω", "omega"),
            ],
            columns=4
        )

        self.add_symbol_group(
            main_layout,
            "Operatoren",
            [
                ("+", "+"),
                ("−", "-"),
                ("×", "*"),
                ("÷", "/"),
                ("=", "="),
                ("≠", "!="),
                ("<", "<"),
                (">", ">"),
                ("≤", "<="),
                ("≥", ">="),
                ("^", "^"),
                ("√", "sqrt("),
                ("(", "("),
                (")", ")"),
                ("[", "["),
                ("]", "]"),
                ("{", "{"),
                ("}", "}"),
            ],
            columns=4
        )

        self.add_symbol_group(
            main_layout,
            "Funktionen",
            [
                ("sin", "sin("),
                ("cos", "cos("),
                ("tan", "tan("),
                ("asin", "asin("),
                ("acos", "acos("),
                ("atan", "atan("),
                ("log", "log("),
                ("ln", "ln("),
                ("exp", "exp("),
                ("abs", "abs("),
                ("sqrt", "sqrt("),
            ],
            columns=3
        )

        self.add_symbol_group(
            main_layout,
            "Analysis / Sonstiges",
            [
                ("∑", "Sum()"),
                ("∫", "Integral()"),
                ("∂", "diff("),
                ("d/dx", "diff(, x)"),
                ("lim", "limit("),
                ("→", "->"),
            ],
            columns=3
        )

        main_layout.addStretch()

    def add_symbol_group(self, parent_layout, title, items, columns=4):
        group_box = QGroupBox(title)
        grid = QGridLayout()
        group_box.setLayout(grid)

        row = 0
        col = 0

        for label, value in items:
            button = QPushButton(label)
            button.clicked.connect(
                lambda checked=False, v=value: self.symbol_selected.emit(v)
            )
            grid.addWidget(button, row, col)

            col += 1
            if col >= columns:
                col = 0
                row += 1

        parent_layout.addWidget(group_box)