import csv
from pathlib import Path


def read_csv_files(files: list[str]) -> list[dict[str, str]]:
    result: list[dict[str, str]] = []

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

            reader.fieldnames = [
                name.strip() if name is not None else "" for name in reader.fieldnames
            ]

            for raw_row in reader:
                clean_row: dict[str, str] = {}

                for k, v in raw_row.items():
                    key = k.strip() if k is not None else ""
                    val = v.strip() if isinstance(v, str) else ""
                    clean_row[key] = val

                result.append(clean_row)

    return result
