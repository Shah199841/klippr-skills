---
title: Web Security Headers Hardener
description: Audits live HTTPS security headers with PowerShell, ships strict JSON header policies, and includes an HTML CSP verification snippet.
category: Security & Audits
tags: [security, headers, csp, powershell]
---

# Web Security Headers Hardener

## Objective
Audit and harden HTTP response headers (HSTS, CSP, X-Content-Type-Options, Referrer-Policy, Permissions-Policy) on any web app.

## What This Skill Does
- Audits live headers against recommended baselines via `scripts/audit_headers.ps1`
- Provides drop-in Firebase/Vercel/Cloudflare header rules in `config/headers.json`
- Includes a CSP check template inside `templates/csp-report.html`

## Input / Output
Input: Live site URL or hosting config. Output: Missing-header report and ready-to-deploy config snippet.
