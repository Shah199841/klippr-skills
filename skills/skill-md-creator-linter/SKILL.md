---
name: skill-md-creator-linter
description: Designs, scaffolds, and lints reusable SKILL.md agent skill packages (frontmatter, progressive-disclosure structure, trigger precision, and script safety checks).
---

# SKILL.md Creator & Quality Linter

## Anatomy of a High-Signal Skill
```text
my-skill/
├── SKILL.md           # Concise instructions + YAML frontmatter (name, description)
├── references/        # Optional deep guides loaded only when needed
├── templates/         # Copy-paste output templates
└── scripts/           # Optional deterministic helpers (safe, documented)
```

## Authoring Rules
1. **`name`:** lowercase `kebab-case`, descriptive, matching the folder name.
2. **`description`:** Under 1,024 chars — clearly state **what it does** AND **when to trigger it**.
3. **Progressive Disclosure:** Keep `SKILL.md` short and operational; push long examples/reference tables into `references/`.
4. **Safety First:** Never embed secrets, telemetry, or unexplained destructive commands (`rm -rf`, piped remote shell installers). Document every permission a helper script needs.
5. **Lint Before Sharing:** Run `python scripts/lint_skill.py path/to/SKILL.md`.
