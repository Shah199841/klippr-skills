---
title: GraphQL Schema & Resolver Auditor
description: Audits GraphQL APIs for N+1 resolver queries, unbounded query depth, breaking schema changes, and missing field-level authorization.
category: Backend & APIs
tags: [graphql, backend, javascript, api]
---

# GraphQL Schema & Resolver Auditor

## Objective
Review GraphQL schemas and resolver code to prevent N+1 database storms, denial-of-service query depth abuse, and authorization leaks.

## What This Skill Does
- Measures maximum query nesting depth with `scripts/check_depth.js`
- Tests risky nested payloads modeled in `assets/sample-query.json`
- Checks every mutation and resolver against `references/security-checklist.md`

## Input / Output
Input: Schema SDL, resolver files, or sample query payload. Output: Severity-ranked findings and DataLoader/depth-limit fixes.
