"""Reproduce the January 2026 Central Park comparison from NOAA's daily CSV."""
import csv
from datetime import date
import sys


def compare(filename):
    days = {}
    with open(filename, newline="", encoding="utf-8-sig") as source:
        for row in csv.DictReader(source):
            if row["STATION"] != "USW00094728" or not row["DATE"].startswith("2026-01-"):
                continue
            day = date.fromisoformat(row["DATE"]).day
            if day in days:
                raise ValueError("Duplicate January day")
            pair = []
            for field in ("SNOW", "SNWD"):
                flag, quality, *_ = row[field + "_ATTRIBUTES"].split(",")
                if quality or not row[field].strip() or int(row[field]) < 0:
                    raise ValueError("Missing or flagged value on " + row["DATE"])
                pair.append(None if flag == "T" else int(row[field]))
            days[day] = pair
    if set(days) != set(range(1, 32)):
        raise ValueError("Expected the complete month")
    for label, require_both in [("Both columns numeric", True), ("Depth numeric", False)]:
        depths = [depth for snow, depth in days.values()
                  if depth is not None and (not require_both or snow is not None)]
        yield [label, len(depths), round(max(depths) / 25.4)]


if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n", quoting=csv.QUOTE_NONNUMERIC)
    writer.writerow(["January filter", "Days", "Highest morning depth (inches)"])
    writer.writerows(compare(sys.argv[1]))
