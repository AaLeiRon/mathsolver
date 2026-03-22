import numpy as np
import sympy as sp


class FunctionPlotter:
    @staticmethod
    def prepare_function(expression_text: str):
        x = sp.symbols("x")
        expr = sp.sympify(expression_text)
        func = sp.lambdify(x, expr, modules=["numpy"])
        return x, expr, func

    @staticmethod
    def generate_plot_data(expression_text: str, x_min=-10, x_max=10, points=1000):
        x, expr, func = FunctionPlotter.prepare_function(expression_text)

        xs = np.linspace(x_min, x_max, points)

        try:
            ys = func(xs)
        except Exception as exc:
            raise ValueError(f"Funktion konnte nicht geplottet werden: {exc}") from exc

        ys = np.array(ys, dtype=float)
        ys[np.isinf(ys)] = np.nan

        return {
            "symbol": x,
            "expression": expr,
            "x_values": xs,
            "y_values": ys
        }