#!/bin/bash
# log-session.sh — SessionEnd hook for STREAMLINE.
#
# Appends one line to _system/session-log.jsonl every time a Claude Code
# session inside the vault ends. Costs zero tokens. Nothing is read or
# summarised here — this only records that a session happened and where its
# transcript lives, so /wrap can file the durable parts later.
#
# Wired in .claude/settings.json as a SessionEnd hook.

set -euo pipefail

VAULT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
LOG="$VAULT/_system/session-log.jsonl"

# Hook payload arrives as JSON on stdin.
INPUT="$(cat || true)"

python3 - "$LOG" <<PY 2>/dev/null || true
import json, sys, datetime, pathlib

log = pathlib.Path(sys.argv[1])
raw = """$INPUT"""

try:
    d = json.loads(raw) if raw.strip() else {}
except Exception:
    d = {}

entry = {
    "ts": datetime.datetime.now().isoformat(timespec="seconds"),
    "session_id": d.get("session_id", ""),
    "transcript": d.get("transcript_path", ""),
    "cwd": d.get("cwd", ""),
    "reason": d.get("reason", ""),
    "processed": False,
}

log.parent.mkdir(parents=True, exist_ok=True)
with log.open("a", encoding="utf-8") as f:
    f.write(json.dumps(entry) + "\n")
PY

exit 0
