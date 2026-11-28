"""Inspect CSV files with the Python standard library."""
import argparse
import csv
import json
from collections import Counter

def inspect_csv(path, delimiter=","):
    with open(path, encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, delimiter=delimiter, strict=True)
        headers = next(reader, None)
        if not headers:
            raise ValueError("CSV has no header")
        missing = [0] * len(headers)
        seen = set()
        rows = duplicates = malformed = 0
        for row in reader:
            rows += 1
            if len(row) != len(headers):
                malformed += 1
                continue
            key = tuple(row)
            duplicates += key in seen
            seen.add(key)
            for i, value in enumerate(row):
                missing[i] += not value.strip()
        return {"rows": rows, "columns": len(headers),
                "duplicate_rows": duplicates, "malformed_rows": malformed,
                "duplicate_headers": [k for k,v in Counter(headers).items() if v > 1],
                "missing_values": [{"column": h, "count": n} for h,n in zip(headers, missing)]}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path")
    parser.add_argument("--delimiter", default=",")
    args = parser.parse_args()
    try:
        print(json.dumps(inspect_csv(args.path, args.delimiter), indent=2))
    except (OSError, ValueError, csv.Error, TypeError) as exc:
        parser.exit(1, f"Error: {exc}\n")

if __name__ == "__main__":
    main()
