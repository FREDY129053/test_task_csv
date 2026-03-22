from .base import BaseReport
from .median_coffee import MedianCoffeeReport
from .mode_mood import ModeMoodReport

REPORTS = {
    MedianCoffeeReport.slug: MedianCoffeeReport,
    ModeMoodReport.slug: ModeMoodReport,
}


def get_report(report_name: str) -> BaseReport:
    report = REPORTS.get(report_name)
    if report is None:
        raise ValueError(f"Неизвестный отчет: {report_name}")

    return report()
