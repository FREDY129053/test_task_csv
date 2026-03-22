from statistics import median

from .base import BaseReport


class MedianCoffeeReport(BaseReport):
    slug = "median-coffee"

    def calculate(self, data: dict[str, list[float]]) -> list[tuple[str, float]]:
        res = [(student, median(values)) for student, values in data.items()]
        return sorted(res, key=lambda item: item[1], reverse=True)
