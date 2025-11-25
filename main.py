from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Iterable, List

from tabulate import tabulate

from reports.factory import available_reports, create_report


def parse_arguments(argv: List[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Developer performance reports")
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        metavar="FILE",
        help="CSV files with developer metrics",
    )
    parser.add_argument(
        "--report",
        required=True,
        choices=sorted(available_reports().keys()),
        help="Report type to generate",
    )
    return parser.parse_args(argv)


def read_rows(file_paths: Iterable[str]) -> List[dict]:
    rows: List[dict] = []
    for path_str in file_paths:
        path = Path(path_str)
        if not path.exists():
            raise FileNotFoundError(path)
        with path.open(newline="", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                rows.append(row)
    return rows


def run(report_name: str, files: Iterable[str]) -> str:
    data = read_rows(files)
    report = create_report(report_name)
    table = report.generate(data)
    return tabulate(
        table,
        headers=report.headers(),
        showindex=range(1, len(table) + 1),
    )


def main(argv: List[str] | None = None) -> None:
    try:
        args = parse_arguments(argv)
        output = run(args.report, args.files)
    except FileNotFoundError as error:
        print(f"File not found: {error}")
        return
    except ValueError as error:
        print(error)
        return

    print(output)


if __name__ == "__main__":
    main()
