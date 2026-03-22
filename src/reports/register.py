from .base import BaseReport
from .median_coffee import MedianCoffeeReport

REPORTS = {
    MedianCoffeeReport.slug: MedianCoffeeReport,
}


def get_report(report_name: str) -> BaseReport:
    report = REPORTS.get(report_name)
    if report is None:
        raise ValueError(f"Неизвестный отчет: {report_name}")

    return report()
