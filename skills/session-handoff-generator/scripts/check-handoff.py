#!/usr/bin/env python3
"""Validate a HANDOFF.md file for size, placeholders, and accidental secrets."""
import re
import sys
from pathlib import Path

SECRET_PATTERNS = [
    (r"AIza[0-9A-Za-z_\-]{30,}", "Possible Google API key"),
    (r"sk-[A-Za-z0-9]{20,}", "Possible OpenAI/API secret key"),
    (r"ghp_[A-Za-z0-9]{30,}", "Possible GitHub personal access token"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "Private key block"),
]

def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python check-handoff.py <path/to/HANDOFF.md>")
        return 2
    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"ERROR: File not found: {path}")
        return 2

    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    errors = []

    if len(lines) > 180:
        errors.append(f"Too long ({len(lines)} lines > 180). Trim raw logs.")
    for pattern, label in SECRET_PATTERNS:
        if re.search(pattern, text):
            errors.append(f"SECRET DETECTED: {label}")
    placeholders = re.findall(r"<(?:YYYY-MM-DD|path/to/|next concrete|exact single)[^>]*>", text)
    if placeholders:
        errors.append(f"Unfilled template placeholders: {len(placeholders)}")

    if errors:
        for e in errors:
            print(f"FAIL: {e}")
        return 1
    print(f"PASS: {path} ({len(lines)} lines, no secrets detected)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
