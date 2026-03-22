from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QLabel
)
from PySide6.QtCore import Signal


class MathInputWidget(QWidget):
    solve_requested = Signal(str)

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        label = QLabel("Gleichung eingeben:")
        layout.addWidget(label)

        input_layout = QHBoxLayout()

        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("z.B. x^2 - 4 = 0")
        input_layout.addWidget(self.input_field)

        self.solve_button = QPushButton("Lösen")
        input_layout.addWidget(self.solve_button)

        layout.addLayout(input_layout)

        self.solve_button.clicked.connect(self.on_solve)
        self.input_field.returnPressed.connect(self.on_solve)

    def on_solve(self):
        text = self.input_field.text().strip()
        self.solve_requested.emit(text)

    def insert_symbol(self, symbol: str):
        current_text = self.input_field.text()
        cursor_pos = self.input_field.cursorPosition()

        new_text = current_text[:cursor_pos] + symbol + current_text[cursor_pos:]
        self.input_field.setText(new_text)
        self.input_field.setCursorPosition(cursor_pos + len(symbol))
        self.input_field.setFocus()