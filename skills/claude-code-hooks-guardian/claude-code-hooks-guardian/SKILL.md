---
title: Claude Code Hooks & Safety Guardian
description: Sets up Claude Code pre-tool and post-tool hooks to block destructive commands, auto-format edited files, and log safe agent actions.
category: DevOps & Cloud
tags: [claude-code, hooks, safety, automation]
---

# Claude Code Hooks & Safety Guardian

## Objective
Configure safe, deterministic Claude Code lifecycle hooks (`PreToolUse`, `PostToolUse`) to guard production branches, secrets, and dangerous shell commands.

## What This Skill Does
- Ships a ready-to-use hook settings snippet inside `config/settings.json`
- Blocks risky commands (`rm -rf /`, force pushes to `main`) via `scripts/pre-tool-check.sh`
- Keeps hooks fast and non-blocking for everyday coding workflows

## Input / Output
Input: Project root and desired guardrails. Output: Hardened Claude Code hooks configuration and shell guard script.
