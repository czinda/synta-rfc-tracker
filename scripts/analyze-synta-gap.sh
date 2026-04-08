#!/usr/bin/env bash
# analyze-synta-gap.sh — Orchestrate a full synta ASN.1 gap analysis run.
#
# Usage:
#   ./scripts/analyze-synta-gap.sh [OPTIONS]
#
# Options:
#   --branch <name>       Synta branch to check out  (default: main)
#   --synta-dir <path>    Path to synta workspace     (default: ../synta)
#   --synta-url <url>     Synta git remote URL        (default: https://codeberg.org/abbra/synta)
#   --skip-mirror         Skip RFC mirror sync
#   --skip-scan           Skip RFC ASN.1 manifest refresh
#   --skip-clone          Use existing synta checkout as-is (no git fetch)
#   --out-dir <path>      Gap report output directory (default: gap-report)
#   --review              Launch interactive module review after analysis
#   --review-area <name>  Pre-filter review to one technology area
#   --review-status <s>   Pre-filter: missing, partial, undecided, all (default: all)
#   -h, --help            Show this help
#
# Pipeline:
#   1. Clone or update synta at the requested branch
#   2. Optionally sync the RFC mirror (scripts/mirror-rfcs.sh)
#   3. Optionally refresh asn1-manifest.json (scripts/identify-asn1-rfcs.py)
#   4. Run the Python gap analysis (scripts/gap_analysis.py)
#   5. Print a diff summary and exit with 0
#   6. Optionally launch the interactive module review (--review)

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(dirname "$SCRIPT_DIR")"

# ── Defaults ──────────────────────────────────────────────────────────────────
BRANCH="main"
SYNTA_DIR="${REPO_ROOT}/../synta"
SYNTA_URL="https://codeberg.org/abbra/synta"
OUT_DIR="${REPO_ROOT}/gap-report"
SKIP_MIRROR=false
SKIP_SCAN=false
SKIP_CLONE=false
RUN_REVIEW=false
REVIEW_AREA=""
REVIEW_STATUS="all"

# ── Argument parsing ──────────────────────────────────────────────────────────
while [[ $# -gt 0 ]]; do
    case "$1" in
        --branch)       BRANCH="$2";     shift 2 ;;
        --synta-dir)    SYNTA_DIR="$2";  shift 2 ;;
        --synta-url)    SYNTA_URL="$2";  shift 2 ;;
        --out-dir)      OUT_DIR="$2";    shift 2 ;;
        --skip-mirror)  SKIP_MIRROR=true; shift ;;
        --skip-scan)    SKIP_SCAN=true;   shift ;;
        --skip-clone)   SKIP_CLONE=true;  shift ;;
        --review)       RUN_REVIEW=true;  shift ;;
        --review-area)  REVIEW_AREA="$2"; shift 2 ;;
        --review-status) REVIEW_STATUS="$2"; shift 2 ;;
        -h|--help)
            sed -n '2,32p' "$0" | grep '^#' | sed 's/^# \?//'
            exit 0 ;;
        *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
done

SYNTA_DIR="$(realpath -m "$SYNTA_DIR")"

log() { echo "[$(date -u '+%H:%M:%S')] $*"; }
step() { echo; echo "══════ $* ══════"; }

# ── Step 1: Synta checkout ────────────────────────────────────────────────────
step "1. Synta workspace"

if $SKIP_CLONE; then
    log "Skipping git operations; using existing checkout at ${SYNTA_DIR}"
    if [[ ! -d "${SYNTA_DIR}/.git" ]]; then
        echo "ERROR: ${SYNTA_DIR} is not a git repository. Remove --skip-clone." >&2
        exit 1
    fi
elif [[ -d "${SYNTA_DIR}/.git" ]]; then
    log "Updating existing checkout at ${SYNTA_DIR} (branch: ${BRANCH})"
    git -C "${SYNTA_DIR}" fetch --quiet origin
    git -C "${SYNTA_DIR}" checkout --quiet "${BRANCH}"
    git -C "${SYNTA_DIR}" reset --quiet --hard "origin/${BRANCH}"
    log "Reset to origin/${BRANCH}"
else
    log "Cloning ${SYNTA_URL} → ${SYNTA_DIR} (branch: ${BRANCH})"
    mkdir -p "$(dirname "${SYNTA_DIR}")"
    git clone --quiet --branch "${BRANCH}" "${SYNTA_URL}" "${SYNTA_DIR}"
fi

SYNTA_COMMIT="$(git -C "${SYNTA_DIR}" rev-parse HEAD)"
SYNTA_SHORT="$(git -C "${SYNTA_DIR}" rev-parse --short HEAD)"
SYNTA_DATE="$(git -C "${SYNTA_DIR}" log -1 --format='%ci')"
log "Synta: branch=${BRANCH}  commit=${SYNTA_SHORT}  date=${SYNTA_DATE}"

# ── Step 2: RFC mirror sync (optional) ───────────────────────────────────────
step "2. RFC mirror"

if $SKIP_MIRROR; then
    log "Skipping mirror sync (--skip-mirror)"
else
    log "Running scripts/mirror-rfcs.sh …"
    cd "${REPO_ROOT}"
    bash "${SCRIPT_DIR}/mirror-rfcs.sh"
fi

# ── Step 3: ASN.1 manifest refresh (optional) ─────────────────────────────────
step "3. ASN.1 manifest"

cd "${REPO_ROOT}"
if $SKIP_SCAN; then
    if [[ ! -f asn1-manifest.json ]]; then
        echo "ERROR: asn1-manifest.json missing and --skip-scan was set." >&2
        exit 1
    fi
    log "Skipping scan (--skip-scan); using existing asn1-manifest.json"
    MANIFEST_AGE=$(( ($(date +%s) - $(stat -c %Y asn1-manifest.json)) / 3600 ))
    log "Manifest age: ${MANIFEST_AGE}h"
    if [[ ${MANIFEST_AGE} -gt 72 ]]; then
        log "WARNING: manifest is older than 72 hours; consider re-running without --skip-scan"
    fi
else
    log "Refreshing asn1-manifest.json …"
    python3 "${SCRIPT_DIR}/identify-asn1-rfcs.py" --output asn1-manifest.json
fi

# ── Step 4: Gap analysis ──────────────────────────────────────────────────────
step "4. Gap analysis"

log "Running gap_analysis.py …"
python3 "${SCRIPT_DIR}/gap_analysis.py" \
    --manifest     "asn1-manifest.json" \
    --synta-dir    "${SYNTA_DIR}" \
    --synta-commit "${SYNTA_COMMIT}" \
    --synta-branch "${BRANCH}" \
    --out-dir      "${OUT_DIR}"

# ── Step 5: Diff summary ──────────────────────────────────────────────────────
step "5. Results"

DIFF_FILE="${OUT_DIR}/diff.json"
if [[ -f "${DIFF_FILE}" ]]; then
    python3 - <<'PYEOF'
import json, sys
from pathlib import Path

diff = json.loads(Path("gap-report/diff.json").read_text())
nc = diff.get("newly_covered", [])
nm = diff.get("newly_missing", [])
np_ = diff.get("newly_partial", [])

print(f"Changes vs previous run ({diff.get('synta_commit_prev','?')[:8]} → {diff.get('synta_commit_curr','?')[:8]}):")
if nc:
    print(f"  ✓ Newly covered ({len(nc)}):")
    for m in nc: print(f"      {m}")
if nm:
    print(f"  ✗ New gaps detected ({len(nm)}):")
    for m in nm: print(f"      {m}")
if np_:
    print(f"  ~ Newly partial ({len(np_)}):")
    for m in np_: print(f"      {m}")
if not nc and not nm and not np_:
    print("  No changes detected.")

prev_c = diff.get("counts_prev", {})
curr_c = diff.get("counts_curr", {})
if prev_c and curr_c:
    print()
    print(f"  {'':20s}  {'prev':>6}  {'curr':>6}  {'delta':>6}")
    for key in ("covered", "missing", "partial", "superseded", "ops_mib"):
        p = prev_c.get(key, 0)
        c = curr_c.get(key, 0)
        delta = c - p
        sign = "+" if delta > 0 else ""
        print(f"  {key:20s}  {p:6d}  {c:6d}  {sign}{delta:5d}")
PYEOF
else
    log "No previous state found; this is the first run."
    log "Counts:"
    python3 -c "
import json
r = json.loads(open('${OUT_DIR}/report.json').read())
for k,v in r['meta']['counts'].items():
    print(f'  {k:20s} {v:5d}')
"
fi

echo
log "Reports written to: ${OUT_DIR}/"
log "  covered.json   — $(python3 -c "import json; print(len(json.load(open('${OUT_DIR}/covered.json'))))" ) modules"
log "  missing.json   — $(python3 -c "import json; print(len(json.load(open('${OUT_DIR}/missing.json'))))" ) modules (priority-ranked)"
log "  summary.md     — human-readable report"
log "  states/        — $(ls "${OUT_DIR}/states/" 2>/dev/null | wc -l) snapshot(s)"

# ── Step 6: Interactive module review (optional) ──────────────────────────────
if $RUN_REVIEW; then
    step "6. Interactive module review"
    REVIEW_ARGS=("--report" "${OUT_DIR}/report.json"
                 "--rejections" "${SCRIPT_DIR}/rejections.json"
                 "--status" "${REVIEW_STATUS}")
    if [[ -n "${REVIEW_AREA}" ]]; then
        REVIEW_ARGS+=("--area" "${REVIEW_AREA}")
    fi
    python3 "${SCRIPT_DIR}/review-modules.py" "${REVIEW_ARGS[@]}"

    # Re-run gap analysis so rejection decisions are reflected in the reports
    log "Re-running gap analysis to apply review decisions …"
    python3 "${SCRIPT_DIR}/gap_analysis.py" \
        --manifest     "asn1-manifest.json" \
        --synta-dir    "${SYNTA_DIR}" \
        --synta-commit "${SYNTA_COMMIT}" \
        --synta-branch "${BRANCH}" \
        --out-dir      "${OUT_DIR}"
    log "Reports updated."
fi
