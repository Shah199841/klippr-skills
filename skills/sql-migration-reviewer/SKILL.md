---
title: Zero-Downtime SQL Migration Reviewer
description: Audits PostgreSQL and MySQL schema migrations for table locks, breaking rollouts, and unsafe column changes before production deploy.
category: Database & SQL
tags: [sql, postgres, migrations, database]
---

# Zero-Downtime SQL Migration Reviewer

## Objective
Prevent production outages and long table locks by auditing SQL migrations for zero-downtime compatibility.

## What This Skill Does
- Detects `ACCESS EXCLUSIVE` locks from `ALTER TABLE`, `ADD COLUMN ... DEFAULT` (legacy), and non-concurrent indexes
- Flags destructive drops or renames that break running app instances during rolling deploys
- Converts risky migrations into safe expand-and-contract multi-step plans
- Verifies rollback safety and `lock_timeout` / `statement_timeout` guards

## Input / Output
Input: SQL migration script (PostgreSQL, MySQL, Prisma, Alembic, or Flyway). Output: Lock risk rating, unsafe statements, and a safe zero-downtime migration rewrite.

## Checklist
- Use `CREATE INDEX CONCURRENTLY` instead of blocking `CREATE INDEX`.
- Add `NOT NULL` constraints with `NOT VALID` followed by `VALIDATE CONSTRAINT`.
- Set explicit `SET lock_timeout = '3s';` before DDL statements.
- Never drop or rename columns still referenced by the currently deployed application version.

## Output Format
- **Risk Level:** `Safe`, `Caution`, or `High Downtime Risk`
- **Blocking Operations Found:** Exact SQL lines and lock type acquired
- **Safe Rewrite:** Expand-and-contract SQL steps with rollback notes
