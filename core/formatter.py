class ResultFormatter:
    @staticmethod
    def format_result(result: dict) -> str:
        lines = []

        lines.append(f"Status: {result.get('status', 'unbekannt')}")
        lines.append(f"Typ: {result.get('type', 'unbekannt')}")

        variable = result.get("variable")
        if variable:
            lines.append(f"Variable: {variable}")

        message = result.get("message")
        if message:
            lines.append(f"Info: {message}")

        simplified = result.get("simplified")
        if simplified is not None:
            lines.append(f"Vereinfacht: {simplified}")

        numerical = result.get("numerical")
        if numerical is not None:
            lines.append(f"Numerisch: {numerical}")

        lines.append("")

        solutions = result.get("solutions", [])
        if solutions:
            lines.append("Lösungen:")
            for i, sol in enumerate(solutions, start=1):
                lines.append(f"  {i}. {sol}")
        else:
            lines.append("Keine Lösungen vorhanden.")

        return "\n".join(lines)