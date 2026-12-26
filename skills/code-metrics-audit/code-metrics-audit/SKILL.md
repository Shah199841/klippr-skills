---
title: Code Complexity & Health Auditor
description: Audits repository files for high cyclomatic complexity, oversized functions, and maintainability hotspots using the bundled Python analyzer.
category: Backend & APIs
tags: [code-quality, refactoring, python, audit]
---

# Code Complexity & Health Auditor

## Objective
Run the bundled `scripts/analyze_complexity.py` script against a codebase, compare results with `references/thresholds.md`, and produce a prioritized refactoring plan.

## What This Skill Does
- Scans source files for oversized functions, deep nesting, and long parameter lists
- Classifies hotspots against the bundled thresholds guide
- Formats findings into the structured JSON report template
- Suggests incremental, low-risk refactors sorted by impact

## Input / Output
Input: Path to source directory or repository. Output: Prioritized maintainability audit using `assets/report-template.json`.
