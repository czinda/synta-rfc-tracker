#!/usr/bin/env bash
# mirror-rfcs.sh — Sync rfcs-text-only from rfc-editor.org into origin/
#
# Usage:
#   ./scripts/mirror-rfcs.sh [--dry-run]
#
# The script mirrors the rfcs-text-only module which includes:
#   in-notes/*.txt
#   in-notes/bcp/*.txt
#   in-notes/fyi/*.txt
#   in-notes/ien/*.txt
#   in-notes/std/*.txt

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(dirname "$SCRIPT_DIR")"
DEST="$REPO_ROOT/origin"
SOURCE="rsync.rfc-editor.org::rfcs-text-only"
LOGFILE="$REPO_ROOT/scripts/mirror.log"

RSYNC_OPTS=(-avz --delete --stats)

if [[ "${1:-}" == "--dry-run" ]]; then
    RSYNC_OPTS+=(--dry-run)
    echo "[dry-run] No files will be transferred."
fi

mkdir -p "$DEST"

echo "[$(date -u '+%Y-%m-%dT%H:%M:%SZ')] Starting RFC mirror sync" | tee -a "$LOGFILE"
echo "  Source : $SOURCE"                                             | tee -a "$LOGFILE"
echo "  Dest   : $DEST"                                              | tee -a "$LOGFILE"

rsync "${RSYNC_OPTS[@]}" "$SOURCE" "$DEST/" 2>&1 | tee -a "$LOGFILE"

echo "[$(date -u '+%Y-%m-%dT%H:%M:%SZ')] Sync complete" | tee -a "$LOGFILE"
