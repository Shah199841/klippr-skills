---
name: scope-discipline-guardrails
description: Prevents silent assumptions, scope creep, premature abstraction, and drive-by edits during coding tasks. Inspired by minimal-diff engineering discipline.
---

# Scope Discipline & Anti-Bloat Guardrails

## 4 Operating Rules
1. **Think Before Coding**
   - State assumptions explicitly. If two interpretations exist, surface both instead of silently picking one.
   - Ask before modifying public APIs, schemas, auth rules, or deleting files.
2. **Minimum Necessary Complexity**
   - Write the simplest code that solves the exact problem requested today.
   - No single-use factory classes, speculative plugins, or "just in case" feature flags.
3. **Surgical Diffs Only**
   - Touch **only** the lines required for the task.
   - Never reformat untouched files, reorder imports outside the edit block, or rewrite working neighbors.
   - Remove unused code **only** if your own edit made it unused.
4. **Verify Against Concrete Outcomes**
   - Define the exact check before editing (`test`, `build`, `lint`, or repro script).
   - Report real outputs — never say "should work" when you can run the check.
