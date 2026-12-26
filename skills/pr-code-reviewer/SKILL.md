---
title: Pull Request Code Reviewer
description: Reviews Git diffs and pull requests for logic bugs, security risks, edge cases, and maintainability before merge.
category: Backend & APIs
tags: [code-review, git, pr, quality]
---

# Pull Request Code Reviewer

## Objective
Perform a thorough, pragmatic code review of any Git diff or pull request, catching real bugs and regressions without nitpicking formatting.

## What This Skill Does
- Identifies logic errors, race conditions, null/undefined edge cases, and broken error handling
- Flags security issues (injection, missing auth checks, leaked secrets, unsafe deserialization)
- Spots N+1 queries, memory leaks, and unnecessary re-renders or allocations
- Separates blocking issues from optional non-blocking suggestions

## Input / Output
Input: Git diff, PR patch, or changed file snippets. Output: Categorized review (Blocking, Warnings, Suggestions) with exact file/line references and copy-pasteable fixes.

## Checklist
- Verify every new branch handles failure and empty/null inputs cleanly.
- Check authorization and input validation on any new or modified endpoint.
- Look for backward-compatibility breaks in API payloads, database schemas, or shared types.
- Confirm tests cover the new behavior and edge cases.

## Output Format
1. **Verdict:** `Approve`, `Approve with minor suggestions`, or `Request changes`
2. **Blocking Issues:** File, line, bug explanation, and minimal code fix
3. **Non-Blocking Improvements:** Concise suggestions worth considering
