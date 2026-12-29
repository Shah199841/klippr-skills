#!/usr/bin/env python3
"""Lint a SKILL.md file for valid YAML frontmatter, description quality, and safety."""
import re
import sys
from pathlib import Path

def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python lint_skill.py <path/to/SKILL.md>")
        return 2
    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"ERROR: Not found: {path}")
        return 2

    text = path.read_text(encoding="utf-8", errors="replace")
    issues = []

    fm = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not fm:
        issues.append("Missing YAML frontmatter block (--- ... ---) at top of file.")
    else:
        header = fm.group(1)
        m_name = re.search(r"^name:\s*(.+)$", header, re.MULTILINE)
        m_desc = re.search(r"^description:\s*(.+)$", header, re.MULTILINE)
        if not m_name:
            issues.append("Frontmatter missing 'name:' field.")
        elif not re.match(r"^[a-z0-9][a-z0-9\-]{1,62}$", m_name.group(1).strip()):
            issues.append(f"Invalid kebab-case name: '{m_name.group(1).strip()}'")
        if not m_desc:
            issues.append("Frontmatter missing 'description:' field.")
        elif len(m_desc.group(1).strip()) > 1024:
            issues.append("Frontmatter 'description:' exceeds 1024 characters.")

    if len(text.splitlines()) > 400:
        issues.append("SKILL.md exceeds 400 lines; move detail to references/.")
    if re.search(r"curl\s+[^\n]*\|\s*(?:sh|bash)", text):
        issues.append("SECURITY WARNING: contains piped 'curl | sh' command.")
    if re.search(r"AIza[0-9A-Za-z_\-]{30,}|sk-[A-Za-z0-9]{20,}", text):
        issues.append("SECURITY ERROR: possible hardcoded API key detected.")

    if issues:
        for i in issues:
            print(f"FAIL: {i}")
        return 1
    print(f"PASS: {path} ({len(text.splitlines())} lines)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
