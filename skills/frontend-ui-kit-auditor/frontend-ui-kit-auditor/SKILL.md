---
title: Frontend UI Kit & Theme Auditor
description: Audits color contrast with TypeScript, validates CSS design tokens, and inspects accessible HTML preview cards and SVG icons.
category: Design
tags: [design-system, typescript, css, svg]
---

# Frontend UI Kit & Theme Auditor

## Objective
Audit UI component palettes, CSS custom properties, HTML card markup, and SVG icon marks against WCAG 2.2 AA standards using the bundled multi-format kit.

## What This Skill Does
- Calculates exact WCAG foreground/background contrast ratios via `scripts/check_contrast.ts`
- Validates semantic button, spacing, and focus-ring tokens in `assets/tokens.css`
- Provides a reference accessible card layout in `templates/preview-card.html`
- Ships a clean geometric vector icon example in `assets/brand-mark.svg`

## Input / Output
Input: Design tokens, component styles, or hex color pairs. Output: Pass/fail contrast audit and accessible token recommendations.
