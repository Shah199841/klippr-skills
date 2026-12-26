#!/usr/bin/env python3
"""Minimal required-field JSON payload validator."""
import json
import sys
from pathlib import Path

def validate(payload_path: Path, schema_path: Path):
    data = json.loads(payload_path.read_text(encoding="utf-8"))
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    missing = [k for k in schema.get("required", []) if k not in data]
    if missing:
        raise SystemExit(f"INVALID: missing required keys: {missing}")
    print("VALID: all required top-level fields present.")

if __name__ == "__main__":
    validate(Path(sys.argv[1]), Path(sys.argv[2]))
