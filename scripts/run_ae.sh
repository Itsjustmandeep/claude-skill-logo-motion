#!/bin/bash
# Run a .jsx script in After Effects (macOS) and print the result file it writes.
# Usage: run_ae.sh script.jsx [result.txt] [timeout_seconds]
# Uses the newest installed version. Override: AE_APP="Adobe After Effects 2025" run_ae.sh ...
set -euo pipefail
[ $# -ge 1 ] || { echo "Usage: run_ae.sh script.jsx [result.txt] [timeout_seconds]" >&2; exit 2; }
JSX="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"; RES="${2:-}"; T="${3:-300}"
[ -f "$JSX" ] || { echo "Script not found: $JSX" >&2; exit 1; }
if [ -z "${AE_APP:-}" ]; then
  P="$(ls -d /Applications/Adobe\ After\ Effects\ */Adobe\ After\ Effects\ [0-9]*.app 2>/dev/null | sort | tail -1 || true)"
  [ -n "$P" ] || { echo "After Effects was not found in /Applications" >&2; exit 1; }
  AE_APP="$(basename "$P" .app)"
fi
if [ -n "$RES" ]; then rm -f "$RES"; fi
osascript -e 'on run argv' -e "with timeout of $T seconds" \
  -e "tell application \"$AE_APP\" to DoScriptFile (item 1 of argv)" \
  -e 'end timeout' -e 'end run' "$JSX" >/dev/null
if [ -n "$RES" ]; then
  for _ in $(seq 20); do [ -s "$RES" ] && break; sleep 0.5; done
  [ -s "$RES" ] || { echo "The script wrote no result to $RES" >&2; exit 1; }
  cat "$RES"; echo
fi
