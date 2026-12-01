"""Stream an official CSV to check its shape without emitting record values."""

import argparse
import csv
import json
from pathlib import Path


def inspect_csv(path: Path, *, headerless: tuple[str, ...] = (), expected_rows: int | None = None) -> dict:
    if expected_rows is not None and expected_rows < 1:
        raise ValueError("expected row count must be positive")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        columns = headerless or tuple(next(reader, ()))
        if not columns or any(not name.strip() for name in columns):
            raise ValueError("CSV requires nonempty column names")
        if len(set(columns)) != len(columns):
            raise ValueError("CSV contains duplicate column names")
        empty = dict.fromkeys(columns, 0)
        rows = 0
        for row in reader:
            if len(row) != len(columns):
                raise ValueError(f"unexpected column count through physical line {reader.line_num}")
            for name, value in zip(columns, row, strict=True):
                empty[name] += not value.strip()
            rows += 1
    if not rows:
        raise ValueError("CSV contains no data rows")
    if expected_rows is not None and rows != expected_rows:
        raise ValueError(f"expected {expected_rows} data rows, found {rows}")
    return {"rows": rows, "columns": list(columns), "empty_cells": empty}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--headerless-columns", type=Path, help="UTF-8 names, one per line")
    parser.add_argument("--expected-rows", type=int, help="Verified row count for this exact asset")
    args = parser.parse_args()
    try:
        names = ()
        if args.headerless_columns:
            names = tuple(args.headerless_columns.read_text(encoding="utf-8-sig").splitlines())
            if not names:
                raise ValueError("headerless column specification is empty")
        print(json.dumps(inspect_csv(args.csv, headerless=names, expected_rows=args.expected_rows), indent=2))
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"error: {error}\n")


if __name__ == "__main__":
    main()
