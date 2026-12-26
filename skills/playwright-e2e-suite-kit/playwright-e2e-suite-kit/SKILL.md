---
title: Playwright E2E Test Suite Kit
description: Generates resilient Playwright smoke and regression tests using TypeScript, JSON config baselines, and role-based selector guidelines.
category: Frontend & UI
tags: [playwright, testing, typescript, e2e]
---

# Playwright E2E Test Suite Kit

## Objective
Write fast, flake-free Playwright end-to-end tests using accessible role selectors, clean isolation, and CI-ready configuration.

## What This Skill Does
- Provides a starter smoke test covering console/network error assertions via `scripts/smoke.spec.ts`
- Ships recommended retry, timeout, and trace settings in `config/playwright-config.json`
- Documents resilient locator patterns in `references/selectors-guide.md`

## Input / Output
Input: App URL and critical user flows. Output: Runnable Playwright spec files with zero arbitrary sleeps.
