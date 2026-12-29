---
name: react-nextjs-perf-rules
description: Audits and optimizes React and Next.js App Router apps for slow loads, request waterfalls, oversized JS bundles, unnecessary re-renders, and poor Core Web Vitals (LCP, INP, CLS).
---

# React & Next.js Performance Playbook

## Audit Order (Biggest Impact First)
1. **Eliminate Waterfalls**
   - Replace sequential `await a(); await b();` with `Promise.all([a(), b()])` when independent.
   - Defer non-critical fetches below the fold behind `<Suspense>`.
2. **Shrink Client JS Bundle**
   - Keep pages/layouts as **Server Components** by default; push `'use client'` to the smallest interactive leaf.
   - Dynamically import heavy charts, editors, and modals (`next/dynamic` or `React.lazy`).
   - Avoid barrel-file imports (`import { icon } from 'huge-lib'`) when direct path imports exist.
3. **Fix LCP & CLS**
   - Preload/prioritize the hero image with explicit `width`/`height` (never `loading="lazy"` on LCP).
   - Reserve space for async widgets/ads/fonts to keep CLS under `0.1`.
4. **Stop Re-render Storms**
   - Colocate fast-changing state (search input, hover) inside small child components instead of top-level layout.
   - Derive values during render rather than syncing with `useEffect`.

## Output Format
Rank findings by **Expected Impact (High/Med/Low)**, exact `file:line`, bottleneck, and minimal patch.
