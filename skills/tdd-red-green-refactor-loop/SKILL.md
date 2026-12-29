---
name: tdd-red-green-refactor-loop
description: Enforces disciplined Test-Driven Development (Red -> Green -> Refactor) with real test execution gates. Use when implementing new business logic, bug fixes, or parsers.
---

# TDD Red-Green-Refactor Loop

## Non-Negotiable Sequence
1. **RED — Write One Failing Test First**
   - Describe observable behavior, not private implementation details.
   - Run the test runner and confirm it fails **for the right reason** (missing feature or reproduced bug, not a syntax error or broken import).
2. **GREEN — Write the Minimum Code to Pass**
   - Do not add speculative abstractions, extra config flags, or unrelated refactors.
   - Re-run the targeted test and confirm it passes.
3. **REFACTOR — Clean Up Without Changing Behavior**
   - Extract helpers only if duplication already exists.
   - Run the full relevant test suite and verify everything stays green.

## Bug Fix Rule
Always reproduce the bug with a failing regression test **before** editing production code.

## Never Do This
- Never mock the exact unit under test.
- Never delete or loosen an assertion just to make CI green.
- Never claim tests pass without printing the actual command output.
