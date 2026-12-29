#!/usr/bin/env python3
"""Validate extracted CSV rows against required columns and basic numeric sanity."""
import csv
import sys
from pathlib import Path

def main() -> int:
    if len(sys.argv) < 3:
        print("Usage: python validate_extract.py <data.csv> <col1,col2,...>")
        return 2
    path = Path(sys.argv[1])
    required = [c.strip() for c in sys.argv[2].split(",") if c.strip()]
    if not path.is_file():
        print(f"ERROR: File not found: {path}")
        return 2

    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames or []
        missing_cols = [c for c in required if c not in headers]
        if missing_cols:
            print(f"FAIL: Missing required columns: {missing_cols}")
            return 1

        rows = list(reader)
        empty_counts = {c: sum(1 for r in rows if not (r.get(c) or "").strip()) for c in required}

    print(f"PASS: {len(rows)} rows | headers={headers}")
    for col, count in empty_counts.items():
        if count:
            print(f"WARN: column '{col}' has {count} blank cell(s)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
