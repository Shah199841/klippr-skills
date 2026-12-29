---
name: session-handoff-generator
description: Creates a concise, verifiable HANDOFF.md snapshot when a coding session grows long or needs to move between agents. Use before starting a fresh conversation or delegating work.
---

# Session Handoff Generator

## Goal
Preserve **decisions, exact file paths, verified facts, and dead ends** while discarding noisy tool output so the next agent starts at full speed with zero guesswork.

## Required Sections (Use `templates/HANDOFF.md`)
1. **Task & Definition of Done** — One short paragraph + exact acceptance checks.
2. **Verified State** — Exact files modified, test results, deployed revision IDs, and what was *actually* verified vs. assumed.
3. **Failed Attempts (Do Not Repeat)** — Specific errors hit and why a path was abandoned.
4. **Hard Constraints** — Security rules, cost limits, forbidden edits, or user preferences.
5. **Next Concrete Step** — The very first command or file edit the next agent should run.

## Quality Gate
Run `python scripts/check-handoff.py HANDOFF.md` to confirm:
- No placeholder `<...>` tokens remain
- No secrets/API keys/tokens were accidentally pasted
- File stays compact (under 180 lines) so it saves context budget.
