# Math Solver App

Ein Python-Desktopprogramm mit **PySide6 / Qt** zur Eingabe, Analyse und Lösung mathematischer Ausdrücke, Gleichungen und Funktionen.

## Aktueller Funktionsumfang

- Eingabe mathematischer Ausdrücke und Gleichungen
- Symbolleiste mit mathematischen Symbolen und Funktionen
- Lösen von Gleichungen mit SymPy
- Auswertung von Ausdrücken wie:
  - `sin(pi/2)`
  - `sqrt(16)`
  - `ln(E)`
- Zeichnen von Funktionen
- Erste Kurvendiskussion mit:
  - Nullstellen
  - y-Achsenabschnitt
  - 1. und 2. Ableitung
  - kritischen Punkten
  - Wendepunkten
  - grober Monotonie
  - grober Krümmung

## Verwendete Technologien

- Python
- PySide6
- SymPy
- Matplotlib
- NumPy

## Projektstruktur

```text
math_solver_app/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── gui/
│   ├── __init__.py
│   ├── main_window.py
│   ├── input_widget.py
│   ├── symbol_toolbar.py
│   ├── solution_panel.py
│   ├── proof_panel.py
│   └── graph_panel.py
│
├── core/
│   ├── __init__.py
│   ├── parser.py
│   ├── classifier.py
│   ├── solver.py
│   ├── numerical_solver.py
│   ├── proof_engine.py
│   ├── steps.py
│   ├── formatter.py
│   ├── plotter.py
│   └── curve_analysis.py
│
├── models/
│   ├── __init__.py
│   ├── equation.py
│   ├── result.py
│   └── step.py
│
├── utils/
│   ├── __init__.py
│   ├── latex_utils.py
│   ├── validation.py
│   └── history.py
│
└── tests/
    ├── __init__.py
    ├── test_parser.py
    ├── test_solver.py
    └── test_proof.py