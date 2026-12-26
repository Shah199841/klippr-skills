---
title: Analytics & Data Pipeline Quality Validator
description: Audits SQL transforms, dbt models, and ETL scripts for silent row fan-outs, NULL join traps, timezone drift, and metric double-counting.
category: Data & Analytics
tags: [sql, dbt, analytics, data-quality]
---

# Analytics & Data Pipeline Quality Validator

## Objective
Catch silent data bugs in analytics queries and ETL pipelines before bad metrics reach executive dashboards.

## What This Skill Does
- Detects accidental many-to-many join fan-outs that inflate sums and counts
- Flags `LEFT JOIN` filters accidentally placed in `WHERE` (turning them into `INNER JOIN`)
- Catches timezone truncation mismatches, `NULL` comparison traps, and divide-by-zero errors
- Suggests automated dbt/SQL uniqueness, not-null, and freshness assertions

## Input / Output
Input: SQL query, dbt model, or Python ETL transform. Output: Data integrity findings, corrected SQL, and automated data test definitions.

## Checklist
- Verify primary key granularity before and after every `JOIN`.
- Check `COUNT(*)` vs `COUNT(DISTINCT id)` when joining one-to-many tables.
- Confirm timestamps are normalized to UTC before date bucketing.
- Guard denominators with `NULLIF(denom, 0)` and handle `NULL` values explicitly with `COALESCE`.

## Output Format
1. **Silent Bug Risks Found**
2. **Corrected Query / Model**
3. **Recommended Data Quality Tests** (`unique`, `not_null`, row-count invariants)
