#!/usr/bin/env bash
set -euo pipefail

PYTHON_BIN="${PYTHON_BIN:-python3}"
if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
  echo "Python 3.10+ is required." >&2
  exit 1
fi

"$PYTHON_BIN" "$(dirname "$0")/qianchuan_cli.py" doctor
"$PYTHON_BIN" "$(dirname "$0")/qianchuan_cli.py" install --force

echo
echo 'Installation complete. Restart Codex, then use $qianchuan-master-optimizer.'
