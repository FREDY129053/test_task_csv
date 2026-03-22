from statistics import median

from .base import BaseReport


class MedianCoffeeReport(BaseReport):
    slug = "median-coffee"
    col_name = "coffee_spent"

    def calculate(self, data: list[dict[str, str]]) -> list[tuple[str, float]]:
        student_and_col: dict[str, list[float]] = {}

        for record in data:
            name = record["student"]
            if name not in student_and_col:
                student_and_col[name] = []

            try:
                student_and_col[name].append(int(record[self.col_name]))
            except ValueError as e:
                raise ValueError(
                    f"Неверный числовой формат для колонки '{self.col_name}'"
                ) from e

        res = [(student, median(values)) for student, values in student_and_col.items()]
        return sorted(res, key=lambda item: item[1], reverse=True)
