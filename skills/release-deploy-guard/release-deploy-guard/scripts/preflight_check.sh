#!/usr/bin/env bash
set -euo pipefail

TARGET_URL="${1:-https://example.com/health}"

echo "[1/3] Checking git working tree..."
if [[ -n "$(git status --porcelain 2>/dev/null || true)" ]]; then
  echo "WARN: Working tree has uncommitted changes."
fi

echo "[2/3] Checking endpoint HTTP status: ${TARGET_URL}"
CODE=$(curl -sS -o /dev/null -w "%{http_code}" --max-time 10 "${TARGET_URL}")
echo "HTTP status: ${CODE}"
if [[ "${CODE}" -lt 200 || "${CODE}" -ge 300 ]]; then
  echo "FAIL: Endpoint returned non-2xx status ${CODE}"
  exit 1
fi

echo "[3/3] Preflight checks passed."
