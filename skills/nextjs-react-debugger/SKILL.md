---
title: React & Next.js Bug Debugger
description: Diagnoses hydration mismatches, stale closures, infinite re-renders, and server/client boundary bugs in React and Next.js apps.
category: Frontend & UI
tags: [react, nextjs, typescript, debugging]
---

# React & Next.js Bug Debugger

## Objective
Pinpoint the exact root cause of React and Next.js runtime, hydration, and state bugs and provide a minimal, idiomatic fix.

## What This Skill Does
- Diagnoses hydration mismatches between SSR HTML and client render
- Traces infinite `useEffect` loops, stale closures, and broken dependency arrays
- Fixes Next.js App Router Server vs Client Component boundary errors
- Eliminates unnecessary re-renders and prop-drilling regressions

## Input / Output
Input: Component code, stack trace, or browser console error. Output: Root cause explanation, minimal diff fix, and regression test case.

## Checklist
- Inspect `useEffect` dependencies and state updates triggered during render.
- Check non-deterministic values (`Date.now()`, `Math.random()`, `window`) rendered during SSR.
- Verify `'use client'` boundaries and serializable props passed from Server Components.
- Confirm event listeners, timers, and subscriptions clean up properly on unmount.

## Output Format
- **Root Cause:** 2-3 sentence explanation of why the bug occurs
- **Minimal Fix:** Clean TypeScript/JSX diff
- **Verification:** Steps or test assertion to confirm the bug stays fixed
