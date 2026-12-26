---
title: PostgreSQL Health & Tuning Pack
description: Diagnoses bloat, locks, and missing indexes using SQL queries, TOML tuning baselines, a Node.js EXPLAIN summarizer, and runbook notes.
category: Database & SQL
tags: [postgres, sql, toml, javascript]
---

# PostgreSQL Health & Tuning Pack

## Objective
Triage slow or overloaded PostgreSQL databases safely using the bundled diagnostic SQL queries, TOML baseline config, JavaScript plan parser, and operational runbook notes.

## What This Skill Does
- Finds active locks, unused indexes, and high sequential scans with `queries/bloat_and_locks.sql`
- Provides safe starting memory and autovacuum targets in `config/pg-tuning.toml`
- Summarizes slow nodes from JSON `EXPLAIN ANALYZE` plans via `scripts/summarize_explain.js`
- Captures safe production escalation steps inside `references/notes.txt`

## Input / Output
Input: PostgreSQL version, RAM/CPU profile, or `EXPLAIN (ANALYZE, FORMAT JSON)` output. Output: Prioritized index, query, and parameter tuning plan.
