---
title: GitHub Actions CI Speed & Security Optimizer
description: Speeds up slow GitHub Actions workflows with dependency caching, path filters, concurrency cancellation, and least-privilege permissions.
category: DevOps & Cloud
tags: [github-actions, ci-cd, devops, automation]
---

# GitHub Actions CI Speed & Security Optimizer

## Objective
Cut CI build times and tighten GitHub Actions workflow security without breaking deployment reliability.

## What This Skill Does
- Adds proper dependency caching (`actions/cache`, `setup-node`/`setup-python` built-in cache)
- Cancels redundant runs on force-pushes with `concurrency` groups
- Locks down `GITHUB_TOKEN` permissions (`permissions: contents: read`) and pins third-party actions
- Splits lint, typecheck, and tests into parallel jobs with path filters

## Input / Output
Input: `.github/workflows/*.yml` file(s). Output: Bottleneck diagnosis, security hardening notes, and optimized workflow YAML.

## Checklist
- Check for missing `concurrency: cancel-in-progress: true` on PR workflows.
- Verify explicit minimal `permissions:` block at workflow or job level.
- Flag `pull_request_target` misuse and unquoted `${{ github.event.* }}` script injection risks.
- Confirm build artifacts are shared instead of rebuilding twice across jobs.

## Output Format
1. **Speed & Security Findings**
2. **Optimized Workflow YAML** (drop-in replacement)
