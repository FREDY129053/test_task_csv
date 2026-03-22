from typing import Any

from tabulate import tabulate


def format_value(val: Any) -> str:
    """Форматирование значений для вывода

    Args:
        val (Any): значения для форматирования

    Returns:
        str: итоговая сформированная строка
    """
    if isinstance(val, float):
        return f"{val:.2f}"
    elif isinstance(val, int):
        return str(val)
    elif isinstance(val, str):
        return val
    else:
        return "UNFORMATTED TYPE"


def print_report(rows: list[tuple[str, Any]], report_slug: str):
    """Вывод отформатированной таблицы отчета

    Args:
        rows (list[tuple[str, Any]]): список данных
        report_slug (str): название отчета
    """
    headers = ["student", report_slug]
    data = [[student, format_value(value)] for student, value in rows]

    print(tabulate(data, headers, tablefmt="pretty"))
