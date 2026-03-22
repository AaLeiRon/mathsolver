import sympy as sp


class CurveAnalyzer:
    @staticmethod
    def safe_eval(expr, x_value):
        x = sp.symbols("x")
        try:
            value = sp.simplify(expr.subs(x, x_value))
            if value.is_real or value.is_number:
                return sp.N(value)
        except Exception:
            return None
        return None

    @staticmethod
    def analyze(expression_text: str):
        x = sp.symbols("x")

        try:
            expr = sp.sympify(expression_text)
        except Exception as exc:
            raise ValueError(f"Ungültige Funktion: {exc}") from exc

        result = {
            "expression": expr,
            "domain": "nicht vollständig bestimmt",
            "y_intercept": None,
            "zeros": [],
            "first_derivative": None,
            "second_derivative": None,
            "critical_points": [],
            "critical_points_detailed": [],
            "inflection_points": [],
            "inflection_points_detailed": [],
            "monotony": [],
            "curvature": []
        }

        # y-Achsenabschnitt
        try:
            y0 = sp.simplify(expr.subs(x, 0))
            if y0.is_real or y0.is_number:
                result["y_intercept"] = y0
        except Exception:
            pass

        # Nullstellen
        try:
            zeros = sp.solve(sp.Eq(expr, 0), x)
            real_zeros = []
            for z in zeros:
                if z.is_real or z.is_number:
                    real_zeros.append(sp.simplify(z))
            result["zeros"] = real_zeros
        except Exception:
            pass

        # Ableitungen
        try:
            first_derivative = sp.diff(expr, x)
            result["first_derivative"] = sp.simplify(first_derivative)
        except Exception:
            pass

        try:
            second_derivative = sp.diff(expr, x, 2)
            result["second_derivative"] = sp.simplify(second_derivative)
        except Exception:
            pass

        # Kritische Stellen
        if result["first_derivative"] is not None:
            try:
                critical = sp.solve(sp.Eq(result["first_derivative"], 0), x)
                real_critical = []
                for c in critical:
                    if c.is_real or c.is_number:
                        real_critical.append(sp.simplify(c))
                result["critical_points"] = real_critical
            except Exception:
                pass

        # Kritische Stellen klassifizieren
        for c in result["critical_points"]:
            y_val = CurveAnalyzer.safe_eval(expr, c)
            point_type = "nicht bestimmt"

            if result["second_derivative"] is not None:
                try:
                    second_val = sp.simplify(result["second_derivative"].subs(x, c))
                    second_val_num = sp.N(second_val)

                    if second_val_num > 0:
                        point_type = "Tiefpunkt"
                    elif second_val_num < 0:
                        point_type = "Hochpunkt"
                    else:
                        point_type = "Sattelpunkt oder nicht eindeutig"
                except Exception:
                    pass

            result["critical_points_detailed"].append({
                "x": c,
                "y": y_val,
                "type": point_type
            })

        # Wendestellen
        if result["second_derivative"] is not None:
            try:
                infl = sp.solve(sp.Eq(result["second_derivative"], 0), x)
                real_infl = []
                for w in infl:
                    if w.is_real or w.is_number:
                        real_infl.append(sp.simplify(w))
                result["inflection_points"] = real_infl
            except Exception:
                pass

        for w in result["inflection_points"]:
            y_val = CurveAnalyzer.safe_eval(expr, w)
            result["inflection_points_detailed"].append({
                "x": w,
                "y": y_val,
                "type": "Wendepunkt"
            })

        # Monotonie grob bestimmen
        if result["critical_points"]:
            try:
                sorted_points = sorted(result["critical_points"], key=lambda v: float(sp.N(v)))
                test_intervals = []

                test_intervals.append(("(-∞, " + str(sorted_points[0]) + ")", float(sp.N(sorted_points[0])) - 1))

                for i in range(len(sorted_points) - 1):
                    left = float(sp.N(sorted_points[i]))
                    right = float(sp.N(sorted_points[i + 1]))
                    mid = (left + right) / 2
                    test_intervals.append((f"({sorted_points[i]}, {sorted_points[i + 1]})", mid))

                test_intervals.append(("(" + str(sorted_points[-1]) + ", ∞)", float(sp.N(sorted_points[-1])) + 1))

                for label, test_x in test_intervals:
                    val = result["first_derivative"].subs(x, test_x)
                    val_num = sp.N(val)
                    if val_num > 0:
                        result["monotony"].append(f"{label}: steigend")
                    elif val_num < 0:
                        result["monotony"].append(f"{label}: fallend")
                    else:
                        result["monotony"].append(f"{label}: nicht bestimmt")
            except Exception:
                pass

        # Krümmung grob bestimmen
        if result["inflection_points"]:
            try:
                sorted_points = sorted(result["inflection_points"], key=lambda v: float(sp.N(v)))
                test_intervals = []

                test_intervals.append(("(-∞, " + str(sorted_points[0]) + ")", float(sp.N(sorted_points[0])) - 1))

                for i in range(len(sorted_points) - 1):
                    left = float(sp.N(sorted_points[i]))
                    right = float(sp.N(sorted_points[i + 1]))
                    mid = (left + right) / 2
                    test_intervals.append((f"({sorted_points[i]}, {sorted_points[i + 1]})", mid))

                test_intervals.append(("(" + str(sorted_points[-1]) + ", ∞)", float(sp.N(sorted_points[-1])) + 1))

                for label, test_x in test_intervals:
                    val = result["second_derivative"].subs(x, test_x)
                    val_num = sp.N(val)
                    if val_num > 0:
                        result["curvature"].append(f"{label}: linksgekrümmt / konvex")
                    elif val_num < 0:
                        result["curvature"].append(f"{label}: rechtsgekrümmt / konkav")
                    else:
                        result["curvature"].append(f"{label}: nicht bestimmt")
            except Exception:
                pass

        return result

    @staticmethod
    def format_analysis(analysis: dict) -> str:
        lines = []

        lines.append(f"Funktion: {analysis.get('expression')}")
        lines.append(f"Definitionsbereich: {analysis.get('domain')}")

        y_intercept = analysis.get("y_intercept")
        if y_intercept is not None:
            lines.append(f"y-Achsenabschnitt: f(0) = {y_intercept}")

        zeros = analysis.get("zeros", [])
        if zeros:
            lines.append("Nullstellen:")
            for i, z in enumerate(zeros, start=1):
                lines.append(f"  {i}. x = {z}")
        else:
            lines.append("Nullstellen: keine oder nicht bestimmt")

        first_derivative = analysis.get("first_derivative")
        if first_derivative is not None:
            lines.append(f"1. Ableitung: f'(x) = {first_derivative}")

        second_derivative = analysis.get("second_derivative")
        if second_derivative is not None:
            lines.append(f"2. Ableitung: f''(x) = {second_derivative}")

        critical_points = analysis.get("critical_points_detailed", [])
        if critical_points:
            lines.append("Extrem- / kritische Punkte:")
            for i, p in enumerate(critical_points, start=1):
                lines.append(f"  {i}. ({p['x']}, {p['y']}) -> {p['type']}")
        else:
            lines.append("Extrem- / kritische Punkte: keine oder nicht bestimmt")

        inflection_points = analysis.get("inflection_points_detailed", [])
        if inflection_points:
            lines.append("Wendepunkte:")
            for i, p in enumerate(inflection_points, start=1):
                lines.append(f"  {i}. ({p['x']}, {p['y']}) -> {p['type']}")
        else:
            lines.append("Wendepunkte: keine oder nicht bestimmt")

        monotony = analysis.get("monotony", [])
        if monotony:
            lines.append("Monotonie:")
            for entry in monotony:
                lines.append(f"  - {entry}")

        curvature = analysis.get("curvature", [])
        if curvature:
            lines.append("Krümmung:")
            for entry in curvature:
                lines.append(f"  - {entry}")

        return "\n".join(lines)