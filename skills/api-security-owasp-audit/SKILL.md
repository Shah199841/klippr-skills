---
title: OWASP API Security Audit Checklist
description: Audits REST and GraphQL APIs against OWASP API Top 10 risks including BOLA, mass assignment, SSRF, and weak rate limiting.
category: Security & Audits
tags: [owasp, api-security, auth, audit]
---

# OWASP API Security Audit Checklist

## Objective
Systematically review API routes, controllers, and auth middleware for exploitable OWASP API Security Top 10 vulnerabilities.

## What This Skill Does
- Checks every resource endpoint for Broken Object Level Authorization (BOLA / IDOR)
- Detects mass assignment, overly broad response fields, and missing schema validation
- Flags SSRF, unauthenticated admin actions, weak JWT validation, and missing rate limits
- Produces concrete, framework-specific remediation snippets

## Input / Output
Input: API route handlers, middleware, or OpenAPI spec. Output: Severity-ranked security findings with exploit scenarios and code fixes.

## Checklist
- Confirm every `GET`/`PATCH`/`DELETE` verifies record ownership (`resource.ownerId === req.user.id`) or explicit role.
- Whitelist allowed request body fields with strict schema validation (Zod/Pydantic/Joi).
- Ensure auth, login, password reset, and public write endpoints enforce rate limiting.
- Check outbound URL fetches for SSRF protections against internal IP ranges (`169.254.169.254`, `127.0.0.1`).

## Output Format
Table of **Severity**, **OWASP Category**, **Endpoint / File**, **Exploit Risk**, and **Concrete Fix**.
