import pandas as pd
import pytest # type: ignore

import main


class DummyPool:
    """Простой контекстный менеджер, который имитирует multiprocessing.Pool.starmap
    и выполняет функции последовательно (без форка процессов)."""

    def __init__(self, processes=None):
        pass

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def starmap(self, func, iterable):
        return [func(*args) for args in iterable]


def make_csv(tmp_path, name: str, header: list, rows: list):
    """Создаёт csv-файл через pandas и возвращает путь к нему."""
    df = pd.DataFrame(rows, columns=header)
    path = tmp_path / name
    df.to_csv(path, index=False, encoding="utf-8")
    return str(path)


def test_check_files_ok(tmp_path):
    f1 = tmp_path / "a.csv"
    f1.write_text("x\n1\n", encoding="utf-8")
    main.check_files([str(f1)])


def test_check_files_missing_raises(tmp_path):
    missing = tmp_path / "no_such_file.csv"
    with pytest.raises(FileNotFoundError) as exc:
        main.check_files([str(missing)])
    assert "не найден" in str(exc.value)


def test_process_file_numeric_and_string(tmp_path):
    header = ["country", "val"]
    rows = [
        ["A", 1],
        ["B", "NaN"],
        ["A", 2.5],
    ]
    path = make_csv(tmp_path, "file.csv", header, rows)
    res = main.process_file(path, "val")
    # Должны быть две страны
    assert set(res.keys()) == {"A", "B"}
    # A -> два числовых значения
    assert isinstance(res["A"].column_values[0], float)
    assert pytest.approx(res["A"].column_values[0]) == 1.0
    assert pytest.approx(res["A"].column_values[1]) == 2.5
    # B -> строка "NaN"
    assert isinstance(res["B"].column_values[0], float)


def test_process_files_sum_numeric(monkeypatch, tmp_path):
    # два файла, суммируем колонку "val"
    header = ["country", "val"]
    rows1 = [["X", 1], ["Y", 2]]
    rows2 = [["X", 3], ["Z", 4]]
    p1 = make_csv(tmp_path, "f1.csv", header, rows1)
    p2 = make_csv(tmp_path, "f2.csv", header, rows2)

    monkeypatch.setattr(main, "Pool", DummyPool)

    res = main.process_files([p1, p2], column="val", report="sum")
    print(res)
    # Результат должен содержать суммы по странам и быть отсортирован по убыванию
    assert list(res.items())[0][0] in {"Z", "X"}
    # Конкретные проверки
    assert pytest.approx(res["X"]) == 4.0
    assert pytest.approx(res["Y"]) == 2.0
    assert pytest.approx(res["Z"]) == 4.0


def test_process_files_typeerror_for_string_column(monkeypatch, tmp_path):
    # Если попросить суммировать строковые значения — должен подняться TypeError с понятным текстом
    header = ["country", "val"]
    rows = [["A", "a"], ["B", "b"]]
    p = make_csv(tmp_path, "s.csv", header, rows)

    monkeypatch.setattr(main, "Pool", DummyPool)

    with pytest.raises(TypeError) as exc:
        main.process_files([p], column="val", report="sum")
    assert "не поддерживается" in str(exc.value)


def test_format_value_numbers_strings_and_other():
    assert main.format_value(1) == "1.00"
    assert main.format_value(1.2345) == "1.23"
    assert main.format_value("hello") == "hello"
    assert main.format_value([1, 2]) == "UNFORMATTED TYPE" # type: ignore


def test_main_invalid_report_format(monkeypatch):
    # get_program_args вернёт плохой report -> main должен поднять ValueError
    monkeypatch.setattr(main, "get_program_args", lambda: (["dummy.csv"], "badformat"))
    monkeypatch.setattr(main, "check_files", lambda files: None)

    with pytest.raises(ValueError) as exc:
        main.main()
    assert "формате" in str(exc.value)


def test_main_prints_table(monkeypatch, capsys):
    # Подменяем входные аргументы и process_files, чтобы main распечатал таблицу
    monkeypatch.setattr(main, "get_program_args", lambda: (["dummy.csv"], "sum-val"))
    monkeypatch.setattr(main, "check_files", lambda files: None)
    # Вернём упорядоченный результат (country -> value)
    monkeypatch.setattr(
        main, "process_files", lambda files, column, report: {"A": 2.0, "B": 1.2345}
    )

    # Вызов main должен распечатать таблицу с отформатированными значениями
    main.main()
    captured = capsys.readouterr()
    assert "ТАБЛИЦА ДЛЯ РАССЧЕТА" in captured.out
    assert "A" in captured.out
    assert (
        "1.23" in captured.out or "2.00" in captured.out
    )  # форматированные числа присутствуют
