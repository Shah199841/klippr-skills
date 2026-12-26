#!/usr/bin/env python3
"""Simple keyword and length evaluator for prompt outputs."""
import csv
import json
import sys
from pathlib import Path

def evaluate(cases_csv: Path, outputs_json: Path):
    outputs = json.loads(outputs_json.read_text(encoding="utf-8"))
    passed = 0
    results = []
    with cases_csv.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            text = outputs.get(row["case_id"], "")
            ok = row["required_keyword"].lower() in text.lower() and len(text.split()) <= int(row["max_words"])
            if ok:
                passed += 1
            results.append({"case_id": row["case_id"], "passed": ok})
    print(json.dumps({"passed": passed, "total": len(results), "results": results}, indent=2))

if __name__ == "__main__":
    evaluate(Path(sys.argv[1]), Path(sys.argv[2]))
