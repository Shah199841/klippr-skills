#!/usr/bin/env python3
"""Compare headers and row counts between two CSV snapshots."""
import csv
import sys
from pathlib import Path

def info(path: Path):
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    return (rows[0] if rows else [], max(0, len(rows) - 1))

if __name__ == "__main__":
    a_cols, a_n = info(Path(sys.argv[1]))
    b_cols, b_n = info(Path(sys.argv[2]))
    print(f"Columns match: {a_cols == b_cols} | Rows: {a_n} vs {b_n} (diff={b_n - a_n})")
