import csv
import os
from argparse import ArgumentParser
from collections import defaultdict
from dataclasses import dataclass, field
from multiprocessing import Pool
from pathlib import Path
from statistics import mean, median, stdev
from typing import Dict, List, Tuple

from tabulate import tabulate

# Тип для значений в колонке
COLUMN_TYPE = float | str


# Структура для хранения данных по странам
@dataclass
class CountryData:
    column_values: List[COLUMN_TYPE] = field(default_factory=list)


# Функции проведения расчетов для отчета
OPS = {
    "average": lambda x: mean(x.column_values),
    # Варианты отчетов по колонке
    "median": lambda x: median(x.column_values),
    "max": lambda x: max(x.column_values),
    "min": lambda x: min(x.column_values),
    "sum": lambda x: sum(x.column_values),
    "std": lambda x: stdev(x.column_values),
}


def get_program_args() -> Tuple[List[str], str]:
    """Получение аргументов программы

    Returns:
        Tuple[List[str], str]: список файлов и отчет в формате '<функция>-<колонка>'
    """
    parser = ArgumentParser(description="Обработка csv-файлов")
    parser.add_argument(
        "--files", type=str, help="Файлы для обработки", required=True, nargs="+"
    )
    parser.add_argument(
        "--report", type=str, help="Отчет для формирования", required=True
    )
    args = parser.parse_args()

    return args.files, args.report


def check_files(files: List[str]):
    """Проверяет наличие файлов по указанному пути

    Args:
        files (List[str]): список файлов для проверки

    Raises:
        FileNotFoundError: ошибка с указанием не найденного файла
    """
    for file in files:
        if not Path(file).is_file():
            raise FileNotFoundError(f"Файл '{file}' не найден! Проверьте путь")


def process_file(filepath: str, column: str) -> Dict[str, CountryData]:
    """Считывает данные из одного .csv файла

    Args:
        filepath (str): путь к файлу
        column (str): колонка, из которой нужно брать данные для отчета

    Returns:
        Dict[str, CountryData]: словарь по странам с их данными
    """
    country_dict: Dict[str, CountryData] = defaultdict(lambda: CountryData())

    with open(filepath, mode="r", encoding="utf-8") as f:
        csv_reader = csv.reader(f)
        header = next(csv_reader)
        col_index = header.index(column)

        for row in csv_reader:
            country = row[0]
            data = country_dict[country]

            try:
                value = float(row[col_index])
            except ValueError:
                value = str(row[col_index])

            data.column_values.append(value)

    return dict(country_dict)


def process_files(files: List[str], column: str, report: str) -> Dict[str, COLUMN_TYPE]:
    """Обработка всех файлов через multiprocessing

    Args:
        files (List[str]): список файлов
        column (str): колонка для отчета
        report (str): операция отчета

    Raises:
        TypeError: операция отчета не выполнима для данного типа колонки

    Returns:
        Dict[str, COLUMN_TYPE]: сформированные данные по странам
    """
    with Pool(processes=os.process_cpu_count()) as pool:
        results = pool.starmap(process_file, [(file, column) for file in files])

    try:
        concat_dict = defaultdict(lambda: CountryData())
        for res in results:
            for k, v in res.items():
                concat_dict[k].column_values.extend(v.column_values)

        res_dict: Dict[str, COLUMN_TYPE] = {
            k: OPS[report](v) for k, v in concat_dict.items()
        }
    except TypeError:
        raise TypeError(f"Отчет '{report}' не поддерживается для данного типа колонки")

    return dict(sorted(res_dict.items(), key=lambda item: item[1], reverse=True))


def format_value(val: COLUMN_TYPE) -> str:
    """Форматирование значений для вывода

    Args:
        val (COLUMN_TYPE): значения для форматирования

    Returns:
        str: итоговая сформированная строка
    """
    if isinstance(val, (int, float)):
        return f"{val:.2f}"
    elif isinstance(val, str):
        return val
    else:
        return "UNFORMATTED TYPE"


def main():
    files, user_report = get_program_args()
    check_files(files)

    try:
        report, column = user_report.split("-")
    except Exception:
        raise ValueError("параметр 'report' должен быть написан в формате '<функция>-<колонка>'")

    sorted_results = process_files(files, column, report)

    headers = ["", "country", column]
    data = [
        [idx, country, format_value(value)]
        for idx, (country, value) in enumerate(sorted_results.items(), start=1)
    ]

    print(f"\nТАБЛИЦА ДЛЯ РАССЧЕТА '{report}' ПО КОЛОНКЕ '{column}'")
    print(tabulate(data, headers, tablefmt="pretty"))


if __name__ == "__main__":
    main()
