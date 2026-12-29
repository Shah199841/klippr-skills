---
name: agents-md-architect
description: Inspects a repository and authors an accurate, maintainable root AGENTS.md plus modular .cursor/rules/*.mdc files compatible with Codex, Cursor, Claude Code, and Antigravity.
---

# AGENTS.md & Cursor Rules Architect

## Discovery First (Read Real Files, Never Guess)
Inspect:
- Package/build manifests (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`)
- CI workflows (`.github/workflows/*`) to extract canonical lint/test/build commands
- Directory structure (top 2 levels) and existing `.cursorrules` / `CLAUDE.md`

## Authoring Rules
1. Keep root `AGENTS.md` **under 120 lines** — agents read it on every session.
2. Put **exact verified commands** (copy-pasteable, matching CI).
3. Move domain-specific conventions (DB migrations, frontend styles, API error format) into glob-scoped `.cursor/rules/*.mdc` files using `templates/rule.mdc`.
4. Include a short **Never Touch / Safety** list (generated folders, migrations already deployed, secrets).
5. End with a **Verification Checklist** defining "done" before committing.
