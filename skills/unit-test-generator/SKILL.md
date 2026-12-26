---
title: High-Signal Unit & Edge-Case Test Generator
description: Writes focused unit tests covering happy paths, boundary conditions, error handling, and regressions without brittle implementation mocking.
category: Frontend & UI
tags: [testing, vitest, jest, pytest]
---

# High-Signal Unit & Edge-Case Test Generator

## Objective
Generate clean, deterministic unit tests that verify observable behavior and catch real regressions instead of testing mocks.

## What This Skill Does
- Maps boundary values, empty inputs, malformed data, and error paths automatically
- Writes isolated, fast tests in Vitest, Jest, or Pytest matching project conventions
- Avoids brittle snapshot overuse and over-mocking of internal helpers
- Uses clear Arrange-Act-Assert structure with descriptive test names

## Input / Output
Input: Function, module, or component source code plus preferred test runner. Output: Complete runnable test file and list of covered edge cases.

## Checklist
- Cover null/undefined/empty string/zero/negative/max-length boundaries.
- Test both success and failure return paths (thrown errors, rejected promises, HTTP 4xx/5xx).
- Keep tests deterministic (mock clocks/randomness only when required).
- Assert on outputs and side effects rather than private implementation details.

## Output Format
1. **Edge-Case Matrix** (short bullet list)
2. **Runnable Test File** (complete, import-ready code)
