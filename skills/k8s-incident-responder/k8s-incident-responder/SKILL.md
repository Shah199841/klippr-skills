---
title: Kubernetes Incident Responder
description: Triages CrashLoopBackOff pods, OOMKills, and failing probes using a Bash diagnostic script, YAML alert rules, and an escalation runbook.
category: DevOps & Cloud
tags: [kubernetes, devops, bash, sre]
---

# Kubernetes Incident Responder

## Objective
Diagnose unhealthy Kubernetes workloads rapidly using read-only `kubectl` triage commands, alert thresholds, and a structured remediation runbook.

## What This Skill Does
- Collects pod status, recent events, and previous container logs via `scripts/triage_pods.sh`
- Cross-checks Prometheus alert thresholds defined in `config/alerts.yaml`
- Walks through safe rollback and resource tuning steps in `references/runbook.md`

## Input / Output
Input: Namespace, pod/deployment name, or `kubectl describe` output. Output: Root cause diagnosis and safe recovery commands.
