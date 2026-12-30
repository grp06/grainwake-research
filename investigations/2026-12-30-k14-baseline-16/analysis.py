"""Check the published calculation against the aggregate inputs in results.csv."""
import csv
from decimal import Decimal
from pathlib import Path

with Path(__file__).with_name("results.csv").open(encoding="utf-8", newline="") as source:
    rows = csv.reader(source)
    headers = next(rows)
    for n, row in enumerate(rows, 2):
        a, b = Decimal(row[1]), Decimal(row[2])
        value = 100 * (a - b) / b
        if abs(value - Decimal(row[3])) > Decimal("0.5") * 10 ** Decimal(-1) + Decimal("1e-10"):
            raise ValueError(f"Row {n} failed")
        print(row[0], headers[3], f"{value:.1f}")
