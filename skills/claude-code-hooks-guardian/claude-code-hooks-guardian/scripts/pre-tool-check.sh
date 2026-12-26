#!/usr/bin/env bash
set -euo pipefail
CMD="${1:-}"
if echo "$CMD" | grep -qE "rm -rf /|git push .*--force.* (main|master)|DROP DATABASE"; then
  echo "BLOCKED by Claude Code Hooks Guardian: risky command detected." >&2
  exit 2
fi
exit 0
