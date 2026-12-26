---
title: Cursor & Codex Monorepo Rules Kit
description: Scaffolds crisp scoped rule files for TypeScript and Python monorepos so Cursor and Codex respect package boundaries and test commands.
category: Frontend & UI
tags: [cursor, codex, monorepo, rules]
---

# Cursor & Codex Monorepo Rules Kit

## Objective
Stop AI coding editors from editing the wrong package or inventing non-existent scripts by scoping clear, concise rules across monorepo workspaces.

## What This Skill Does
- Provides starter package-boundary and naming rules in `config/rules.yaml`
- Explains workspace-specific context hygiene in `references/monorepo-tips.md`
- Keeps instructions compact so both Cursor and Codex stay accurate on large repos

## Input / Output
Input: Monorepo structure (`apps/`, `packages/`, package manager). Output: Scoped workspace rule files tailored to each package.
