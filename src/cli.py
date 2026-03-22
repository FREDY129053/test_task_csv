from argparse import ArgumentParser, Namespace

ALLOW_REPORTS = [
    "median-coffee",
    "mode-mood",
    "sum-sleep",
]

def get_program_args() -> Namespace:
    """Получение аргументов программы

    Returns:
        Tuple[List[str], str]: список файлов и отчет в формате '<функция>-<колонка>'
    """
    parser = ArgumentParser(description="Обработка csv-файлов")
    parser.add_argument(
        "--files", help="Файлы .csv для обработки", required=True, nargs="+"
    )
    parser.add_argument(
        "--report",
        type=str,
        help="Отчет для формирования, например: median-coffee",
        required=True,
        choices=ALLOW_REPORTS,
    )

    return parser.parse_args()
