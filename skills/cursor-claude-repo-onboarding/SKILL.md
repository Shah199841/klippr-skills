---
title: AI Coding Agent Repo Onboarding Guide
description: Generates a concise AGENTS.md or CLAUDE.md project context file so AI coding assistants follow your exact stack, commands, and conventions.
category: AI & Prompts
tags: [ai-agents, claude, cursor, onboarding]
---

# AI Coding Agent Repo Onboarding Guide

## Objective
Audit a codebase and generate a tight, high-signal instruction file (`AGENTS.md` / `CLAUDE.md`) that keeps AI coding tools accurate and consistent.

## What This Skill Does
- Documents exact build, lint, test, and dev commands without fluff
- Captures folder structure, architectural boundaries, and naming conventions
- Highlights project-specific gotchas, forbidden patterns, and environment rules
- Keeps total token length compact so it stays effective in every session

## Input / Output
Input: `package.json` / `pyproject.toml`, directory tree, and key config files. Output: Copy-pasteable `AGENTS.md` under 120 lines.

## Checklist
- Include only verified commands and real file paths from the repository.
- Specify error-handling, styling, state-management, and testing conventions.
- Call out generated files or sensitive configs that agents must not edit directly.
- Avoid generic coding advice that wastes context window tokens.

## Output Format
Clean Markdown `AGENTS.md` with sections: **Stack**, **Commands**, **Project Map**, **Conventions**, and **Do Not Touch**.
