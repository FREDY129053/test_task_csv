import csv
from collections import defaultdict
from pathlib import Path

from models import StudentData


def read_csv_files(
    files: list[str], column_name: str = "coffee_spent"
) -> dict[str, StudentData]:
    result: dict[str, StudentData] = defaultdict(lambda: StudentData())

    for file_path in files:
        path = Path(file_path)
        if not path.is_file():
            raise FileNotFoundError(f"Файл не найден: '{file_path}'")

        with path.open(mode="r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames is None:
                continue

            if "student" not in reader.fieldnames:
                raise ValueError("CSV файл должен содержать колнку 'student'")

            if column_name not in reader.fieldnames:
                raise ValueError(f"CSV файл должен содержать колонку '{column_name}'")

            for row in reader:
                student = row["student"].strip()
                raw_value = row[column_name].strip()

                if not student:
                    continue

                try:
                    val = float(raw_value)
                except ValueError as e:
                    raise ValueError(
                        f"Неверное числовое значение '{raw_value}' в файле '{file_path}'"
                    ) from e

                result[student].coffee_spent.append(val)

    return result
