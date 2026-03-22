from statistics import mode

from .base import BaseReport


class ModeMoodReport(BaseReport):
    slug = "mode-mood"
    col_name = "mood"

    def calculate(self, data: list[dict[str, str]]) -> list[tuple[str, str]]:
        student_and_col: dict[str, list[str]] = {}

        for record in data:
            name = record["student"]
            if name not in student_and_col:
                student_and_col[name] = []

            student_and_col[name].append(record[self.col_name])

        res = [(student, mode(values)) for student, values in student_and_col.items()]
        return sorted(res, key=lambda item: item[1], reverse=True)
