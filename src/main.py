from cli import get_program_args
from reader import read_csv_files
from reports.register import get_report
from helpers import print_report


def main():
    args = get_program_args()

    report = get_report(args.report)
    data = read_csv_files(args.files)

    normalized_data = {student: values.coffee_spent for student, values in data.items()}

    res = report.calculate(normalized_data)
    print_report(res, report.slug)


if __name__ == "__main__":
    main()
