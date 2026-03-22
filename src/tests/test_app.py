from argparse import Namespace
from contextlib import nullcontext

import pandas as pd
import pytest

import helpers
import main


def make_csv(tmp_path, name: str, header: list, rows: list):
    """Создаёт csv-файл через pandas и возвращает путь к нему."""
    df = pd.DataFrame(rows, columns=header)
    path = tmp_path / name
    df.to_csv(path, index=False, encoding="utf-8")
    return str(path)


def test_check_read_file(tmp_path):
    f1 = tmp_path / "good1.csv"
    f1.write_text("student", encoding="utf-8")

    f2 = tmp_path / "good2.csv"
    f2.write_text("student,mood\nRodion,good", encoding="utf-8")

    data = [{"student": "Rodion", "mood": "good"}]

    assert main.read_csv_files([f1, f2]) == data

    f3 = tmp_path / "bad1.csv"
    with pytest.raises(FileNotFoundError, match=r"Файл не найден"):
        main.read_csv_files([f3])

    f3.write_text("ahahahaha", encoding="utf-8")
    with pytest.raises(ValueError, match=r"'student'"):
        main.read_csv_files([f3])


@pytest.mark.parametrize(
    "report_name, expected",
    [
        ("median-coffee", nullcontext()),
        ("mode-mood", nullcontext()),
        ("unknown", pytest.raises(ValueError, match=r"Неизвестный отчет")),
        (69, pytest.raises(ValueError, match=r"Неизвестный отчет")),
    ],
)
def test_get_report(report_name, expected):
    with expected:
        main.get_report(report_name)


@pytest.mark.parametrize(
    "report_name, expected",
    [
        (
            "median-coffee",
            [
                ("Unknown", 999),
                ("Third", 69),
                ("First", 29.5),
                ("Second", 0),
                ("Fourth", 0),
            ],
        ),
        (
            "mode-mood",
            [
                ("First", "устал"),
                ("Third", "норм"),
                ("Unknown", "норм"),
                ("Second", "зомби"),
                ("Fourth", "зомби"),
            ],
        ),
    ],
)
def test_reports_calc(tmp_path, report_name, expected):
    header = ["student", "coffee_spent", "mood"]
    rows1 = [["First", 50, "устал"], ["Second", 0, "зомби"], ["Third", 69, "норм"]]
    rows2 = [["First", 9, "устал"], ["Fourth", 0, "зомби"], ["Unknown", 999, "норм"]]
    path1 = make_csv(tmp_path, "ok1.csv", header, rows1)
    path2 = make_csv(tmp_path, "ok2.csv", header, rows2)

    data = main.read_csv_files([path1, path2])
    report = main.get_report(report_name)

    assert report.calculate(data) == expected


def test_format_value_numbers_strings_and_other():
    assert helpers.format_value(1) == "1"
    assert helpers.format_value(1.2345) == "1.23"
    assert helpers.format_value("hello") == "hello"
    assert helpers.format_value([1, 2]) == "UNFORMATTED TYPE"


def test_printed_output(tmp_path, monkeypatch, capsys):
    f = tmp_path / "print.csv"
    f.write_text("student,coffee_spent\nIDK1,20\nIDK2,40", encoding="utf-8")

    args = Namespace(files=[f], report="median-coffee")
    
    monkeypatch.setattr(main, "get_program_args", lambda: args)

    main.main()
    captured = capsys.readouterr()
    assert "median-coffee" and "student" in captured.out
    assert "IDK1" in captured.out
    assert "20" in captured.out and "40" in captured.out
