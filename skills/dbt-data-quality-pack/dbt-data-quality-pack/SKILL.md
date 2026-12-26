---
title: dbt Data Quality & Reconciliation Kit
description: Reconciles warehouse table totals with SQL, validates dbt YAML schema tests, and checks CSV export drift with a Python script.
category: Data & Analytics
tags: [dbt, sql, python, data-quality]
---

# dbt Data Quality & Reconciliation Kit

## Objective
Verify analytics table accuracy after ETL changes using SQL row/sum reconciliation queries, dbt YAML test templates, and a Python CSV drift checker.

## What This Skill Does
- Compares source vs staging row counts and sums via `queries/reconcile_totals.sql`
- Defines starter `unique`, `not_null`, and `accepted_values` tests in `assets/schema-tests.yaml`
- Detects column or row count drift between CSV snapshots via `scripts/check_csv_drift.py`

## Input / Output
Input: Source/target table names or CSV exports. Output: Reconciliation report highlighting mismatches.
