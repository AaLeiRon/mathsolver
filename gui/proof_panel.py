from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class ProofPanel(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        label = QLabel("Beweismodus (kommt später)")
        layout.addWidget(label)