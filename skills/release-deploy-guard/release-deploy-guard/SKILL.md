---
title: Release Deploy Guard
description: Runs pre-release Shell and PowerShell checks, validates deployment YAML policy, and verifies SLO readiness from CSV checklists before shipping.
category: DevOps & Cloud
tags: [deploy, bash, powershell, yaml]
---

# Release Deploy Guard

## Objective
Run repeatable pre-deploy and post-deploy verification checks using the bundled Bash script, PowerShell health check, YAML policy, and CSV SLO checklist.

## What This Skill Does
- Validates required environment variables and clean Git status via `scripts/preflight_check.sh`
- Checks live HTTPS endpoint latency and status via `scripts/verify_health.ps1`
- Enforces rollback and error-budget thresholds defined in `config/deploy-policy.yaml`
- Tracks go/no-go sign-off items using `assets/slo-checklist.csv`

## Input / Output
Input: Target URL, environment (`staging`/`production`), and release version. Output: Go/No-Go deployment report with any failing checks.
