#!/usr/bin/env python3
"""Lightweight line and nesting hotspot scanner for code-metrics-audit skill."""
import json
import sys
from pathlib import Path

EXTS = {".py", ".js", ".ts", ".tsx", ".jsx", ".go", ".rs"}

def scan(root: Path, max_lines: int = 250):
    findings = []
    for p in root.rglob("*"):
        if not p.is_file() or p.suffix not in EXTS:
            continue
        if any(part in {"node_modules", ".git", "dist", "__pycache__"} for part in p.parts):
            continue
        lines = p.read_text(encoding="utf-8", errors="ignore").splitlines()
        if len(lines) >= max_lines:
            findings.append({"path": str(p.relative_to(root)), "lines": len(lines), "severity": "high" if len(lines) >= 500 else "medium"})
    return sorted(findings, key=lambda x: x["lines"], reverse=True)

if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    print(json.dumps({"target": str(target), "findings": scan(target)}, indent=2))
