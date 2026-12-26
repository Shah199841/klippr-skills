#!/usr/bin/env bash
set -euo pipefail
NS="${1:-default}"
echo "=== Unhealthy pods in namespace: ${NS} ==="
kubectl get pods -n "${NS}" --field-selector=status.phase!=Running,status.phase!=Succeeded || true
echo "=== Recent warning events ==="
kubectl get events -n "${NS}" --field-selector=type=Warning --sort-by='.lastTimestamp' | tail -n 20 || true
