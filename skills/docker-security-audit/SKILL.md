---
title: Dockerfile & Container Security Auditor
description: Audits Dockerfiles and Compose configs for root privileges, bloated layers, leaked secrets, and unpinned base images.
category: Security & Audits
tags: [docker, security, devops, containers]
---

# Dockerfile & Container Security Auditor

## Objective
Harden Dockerfiles and container configurations for production by removing security vulnerabilities, secret leaks, and image bloat.

## What This Skill Does
- Flags containers running as `root` and suggests least-privilege non-root `USER` setup
- Detects hardcoded secrets, build-arg credential leaks, and missing `.dockerignore` entries
- Recommends multi-stage builds and pinned image digests to cut attack surface and size
- Checks healthchecks, read-only filesystems, and dropped Linux capabilities

## Input / Output
Input: `Dockerfile`, `docker-compose.yml`, or `.dockerignore`. Output: Severity-ranked findings table plus a hardened multi-stage `Dockerfile`.

## Checklist
- Confirm base image tags are pinned (avoid `:latest`) and use minimal variants (`alpine` or `distroless`).
- Ensure build secrets use BuildKit `--mount=type=secret` instead of `ENV` or `ARG`.
- Verify a non-root user owns runtime directories and executes `ENTRYPOINT`/`CMD`.
- Confirm dev dependencies and package manager caches are stripped from the final stage.

## Output Format
1. **Findings Table:** Severity, Line, Risk, Remediation
2. **Hardened Dockerfile:** Complete drop-in replacement
