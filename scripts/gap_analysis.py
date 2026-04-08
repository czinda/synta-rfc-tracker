#!/usr/bin/env python3
"""
gap_analysis.py — Compare the RFC ASN.1 module inventory against synta.

Reads:
  asn1-manifest.json                       RFC modules detected by identify-asn1-rfcs.py
  <synta_dir>/asn1/*.asn1                  schemas currently used by synta
  <synta_dir>/*/build.rs                   maps each schema file → synta crate
  origin/<rfc>.txt                         RFC text (for IMPORTS extraction)
  scripts/rejections.json                  per-module rejection decisions (optional)

Writes:
  gap-report/covered.json
  gap-report/missing.json                  priority-ranked, ready for synta-implementer
  gap-report/rejected.json                 modules suppressed by rejection decisions
  gap-report/summary.md
  gap-report/report.json
  gap-report/states/<timestamp>-<commit>.json
  gap-report/diff.json                     diff from previous state (if any)
"""

import argparse
import json
import os
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

# ── Module name normalisation ─────────────────────────────────────────────────

def _norm(name: str) -> str:
    """Case-fold + strip hyphens for fuzzy matching."""
    return re.sub(r"[-_\s]", "", name).lower()


# ── Synta coverage map ────────────────────────────────────────────────────────

# build.rs file → crate name (relative path segment)
_CRATE_OF_BUILD_RS = {
    "synta-certificate": "synta-certificate",
    "synta-krb5":        "synta-krb5",
    "synta-mtc":         "synta-mtc",
    "synta-x509-verification": "synta-x509-verification",
}

# ASN.1 DEFINITIONS detector (same as scanner)
_DEFS_RE = re.compile(
    r"DEFINITIONS(?:\s+(?:EXPLICIT|IMPLICIT|AUTOMATIC)\s+TAGS)?\s*::="
)
_IDENT_RE = re.compile(r"^([A-Za-z][A-Za-z0-9-]{2,})$")
_STOPWORDS = frozenset({
    "END", "BEGIN", "FROM", "IMPORTS", "EXPORTS", "DEFINITIONS",
    "EXPLICIT", "IMPLICIT", "AUTOMATIC", "TAGS", "MODULE",
})


def _extract_module_names(text: str) -> list[str]:
    """Extract all module names declared in an ASN.1 text (same logic as scanner)."""
    lines = text.splitlines()
    modules: list[str] = []
    seen: set[str] = set()

    for i, line in enumerate(lines):
        if not _DEFS_RE.search(line):
            continue
        # same-line name
        m = re.match(
            r"\s*([A-Za-z][A-Za-z0-9-]+)\s*(?:\{[^}]*\})?\s*DEFINITIONS", line
        )
        name = m.group(1) if m and m.group(1) not in _STOPWORDS else None

        # lookback
        if not name:
            for j in range(i - 1, max(-1, i - 25), -1):
                s = lines[j].strip()
                if not s or s[0] in "{}-" or s[0].isdigit():
                    continue
                tok = s.split()[0].rstrip(",;{")
                if _IDENT_RE.match(tok) and tok not in _STOPWORDS:
                    name = tok
                    break
                if s.endswith(".") or s.endswith(":"):
                    break

        if name and name not in seen:
            modules.append(name)
            seen.add(name)

    return modules


def _crate_for_schema(schema_path: Path, synta_dir: Path) -> str:
    """Return the synta crate name that references this schema file in its build.rs."""
    fname = schema_path.name
    for build_rs in synta_dir.rglob("build.rs"):
        try:
            content = build_rs.read_text(errors="replace")
        except OSError:
            continue
        if fname in content:
            # crate directory is build_rs's parent
            crate_dir = build_rs.parent.name
            return crate_dir
    return "synta-unknown"


def load_aliases(aliases_path: Path) -> dict[str, str]:
    """
    Load module-aliases.json and return a flat dict:
      { rfc_module_name: synta_module_name }
    Returns an empty dict if the file does not exist.
    """
    if not aliases_path.exists():
        return {}
    data = json.loads(aliases_path.read_text())
    return {rfc_name: entry["synta_module"]
            for rfc_name, entry in data.get("aliases", {}).items()}


def load_approvals(approvals_path: Path) -> dict[str, dict]:
    """
    Load scripts/approvals.json and return a dict keyed by module name:
      { module_name: { "reason": str, "rfc": int, "decided": str } }
    Returns an empty dict if the file does not exist.
    """
    if not approvals_path.exists():
        return {}
    data = json.loads(approvals_path.read_text())
    return dict(data.get("approvals", {}))


def load_rejections(rejections_path: Path) -> dict[str, dict]:
    """
    Load scripts/rejections.json and return a dict keyed by module name:
      { module_name: { "status": str, "reason": str, "rfc": int, "decided": str } }

    Valid status values:
      "deferred"         — valid module but not a priority; may revisit later
      "out-of-scope"     — explicitly outside synta's scope; will not implement
      "scanner-artefact" — not a real ASN.1 module; scanner extraction error

    Returns an empty dict if the file does not exist.
    """
    if not rejections_path.exists():
        return {}
    data = json.loads(rejections_path.read_text())
    return dict(data.get("rejections", {}))


def build_synta_coverage(synta_dir: Path) -> dict[str, dict]:
    """
    Parse all *.asn1 files in synta_dir/asn1/ and return a coverage map:
      { module_name: { "schema_file": str, "synta_crate": str, "norm": str } }
    The map includes both exact and normalised keys for fuzzy lookup.
    """
    asn1_dir = synta_dir / "asn1"
    coverage: dict[str, dict] = {}     # exact name → record
    norm_map: dict[str, str] = {}      # normalised name → exact name

    for schema_path in sorted(asn1_dir.glob("*.asn1")):
        try:
            text = schema_path.read_text(errors="replace")
        except OSError:
            continue
        crate = _crate_for_schema(schema_path, synta_dir)
        for module_name in _extract_module_names(text):
            record = {
                "module": module_name,
                "schema_file": schema_path.name,
                "synta_crate": crate,
            }
            coverage[module_name] = record
            norm_map[_norm(module_name)] = module_name

    return coverage, norm_map


def lookup_coverage(module_name: str,
                    coverage: dict, norm_map: dict,
                    aliases: dict[str, str] | None = None) -> dict | None:
    """
    Return a coverage record for module_name.
    Lookup order:
      1. Exact match in coverage
      2. Normalised (case-fold + strip hyphens) match
      3. Alias match via module-aliases.json
    The returned record gains a 'matched_via' key ('exact', 'normalized', or 'alias').
    """
    if module_name in coverage:
        return {**coverage[module_name], "matched_via": "exact"}
    n = _norm(module_name)
    if n in norm_map:
        return {**coverage[norm_map[n]], "matched_via": "normalized"}
    if aliases and module_name in aliases:
        synta_mod = aliases[module_name]
        if synta_mod in coverage:
            return {**coverage[synta_mod], "matched_via": "alias",
                    "alias_source": module_name, "alias_target": synta_mod}
    return None


# ── RFC metadata helpers ───────────────────────────────────────────────────────

def _rfc_obsoletes(rfc_text_head: str) -> list[int]:
    """Extract RFC numbers listed in the 'Obsoletes:' header field."""
    m = re.search(r"Obsoletes:\s*([\d,\s]+)", rfc_text_head, re.IGNORECASE)
    if not m:
        return []
    return [int(x.strip()) for x in m.group(1).split(",") if x.strip().isdigit()]


def _rfc_status(rfc_text_head: str) -> str:
    """Return the RFC status string (e.g. 'PROPOSED STANDARD', 'HISTORIC')."""
    m = re.search(
        r"Status of This Memo.*?"
        r"(Internet Standard|Proposed Standard|Draft Standard|"
        r"Best Current Practice|Informational|Experimental|Historic)",
        rfc_text_head, re.IGNORECASE | re.DOTALL,
    )
    return m.group(1).upper() if m else "UNKNOWN"


def _extract_asn1_module_text(rfc_text: str, module_name: str) -> str | None:
    """
    Extract the full DEFINITIONS … BEGIN … END block for a specific module
    from an RFC text file.  Returns None if not found.
    """
    lines = rfc_text.splitlines()
    start = None
    # Locate the DEFINITIONS line closest to where the module name appears
    for i, line in enumerate(lines):
        if "DEFINITIONS" not in line or "::=" not in line:
            continue
        # Check that module_name is on or just before this line
        window = "\n".join(lines[max(0, i - 5): i + 1])
        if module_name in window:
            start = i
            break

    if start is None:
        return None

    # Find BEGIN (may be on the same line or a few lines after)
    begin = None
    for i in range(start, min(len(lines), start + 10)):
        if re.search(r"\bBEGIN\b", lines[i]):
            begin = i
            break
    if begin is None:
        return None

    # Find matching END
    depth = 0
    for i in range(begin, len(lines)):
        if re.search(r"\bBEGIN\b", lines[i]):
            depth += 1
        if re.search(r"\bEND\b", lines[i]) and not re.search(r"END-OF|ENDIF", lines[i]):
            depth -= 1
            if depth == 0:
                return "\n".join(lines[start: i + 1])

    return None  # malformed (no matching END)


def extract_imports(module_text: str) -> dict[str, list[str]]:
    """
    Parse IMPORTS clause from an ASN.1 module text.
    Returns { module_name: [imported_types] }.
    """
    m = re.search(r"\bIMPORTS\b(.*?);", module_text, re.DOTALL)
    if not m:
        return {}
    imports_block = m.group(1)
    result: dict[str, list[str]] = {}
    for clause in re.finditer(
        r"([A-Za-z0-9{},\s-]+?)\s+FROM\s+([A-Za-z][A-Za-z0-9-]*)",
        imports_block,
    ):
        types_raw = clause.group(1)
        from_module = clause.group(2).strip()
        types = [
            t.strip().rstrip(",")
            for t in re.split(r"[,\s]+", types_raw)
            if re.match(r"[A-Za-z]", t.strip())
        ]
        if from_module and types:
            result[from_module] = types
    return result


# ── Priority scoring ───────────────────────────────────────────────────────────

AREA_SCORES = {
    "security":      40,
    "applications":  30,
    "internet":      20,
    "routing":       15,
    "realtime":      10,
    "transport":     10,
    "ops":            5,
    "uncategorized":  5,
}

STATUS_SCORES = {
    "INTERNET STANDARD": 15,
    "PROPOSED STANDARD": 15,
    "DRAFT STANDARD":    15,
    "BEST CURRENT PRACTICE": 15,
    "INFORMATIONAL":      5,
    "EXPERIMENTAL":       5,
    "HISTORIC":         -30,
    "UNKNOWN":            0,
}


def score_module(area: str, rfc_num: int | None, rfc_status: str,
                 imports_covered: int, imports_missing: int) -> int:
    s = AREA_SCORES.get(area, 5)
    s += STATUS_SCORES.get(rfc_status, 0)
    if rfc_num and rfc_num >= 7000:
        s += 10
    if imports_missing == 0:
        s += 25
    elif imports_missing == 1:
        s += 10
    else:
        s -= 10
    return s


# ── Main analysis ─────────────────────────────────────────────────────────────

def classify_module(module_name: str, area: str) -> str | None:
    """Pre-classify obvious out-of-scope modules; return classification or None."""
    # SNMP MIBs are out of scope for synta
    if "MIB" in module_name.upper():
        return "ops-mib"
    # Area-level ops modules without MIB in name are still likely management schemas
    # but we leave them for case-by-case analysis — return None to let normal flow handle
    return None


# Module-name prefixes that unambiguously belong to a specific crate,
# regardless of what their IMPORTS resolve to.
_CRATE_BY_NAME_PREFIX: list[tuple[str, str]] = [
    # Kerberos and GSS-API modules always go to synta-krb5
    ("kerberosv5",     "synta-krb5"),
    ("kerberos",       "synta-krb5"),
    ("gssapi",         "synta-krb5"),   # GSS-API, GSSAPI, GssapiKerberos, …
    ("gssap",          "synta-krb5"),   # GSS-AP* variants
    ("spnego",         "synta-krb5"),
    ("kerberosfast",   "synta-krb5"),
    ("pkinit",         "synta-krb5"),
    ("othername",      "synta-krb5"),   # Kerberos OtherName extensions
    ("otpkerberos",    "synta-krb5"),
    # MTC always goes to synta-mtc
    ("mtc",            "synta-mtc"),
]


def _crate_by_module_name(module_name: str) -> str | None:
    """
    Return a crate override based on the module name alone, or None if no
    name-based rule matches.  Normalises the name before comparison so that
    hyphens and capitalisation differences don't matter.
    """
    n = _norm(module_name)   # lower-case, hyphens stripped
    for prefix, crate in _CRATE_BY_NAME_PREFIX:
        if n.startswith(prefix):
            return crate
    return None


def synta_crate_for_imports(
    module_name: str,
    imports: dict[str, list[str]],
    coverage: dict,
    norm_map: dict,
    aliases: dict[str, str] | None = None,
) -> str:
    """
    Suggest the synta crate to add module_name to.

    Resolution order:
      1. Name-based override  (e.g. KerberosV5* → synta-krb5 regardless of imports)
      2. Import-vote          (crate covering the most imported modules wins)
      3. Fallback             ("synta-new" when no imports resolve)
    """
    # 1. Name-based override — prevents Kerberos modules from being sent to
    #    synta-certificate just because they import PKIX types.
    name_crate = _crate_by_module_name(module_name)
    if name_crate:
        return name_crate

    # 2. Import vote
    crate_votes: dict[str, int] = defaultdict(int)
    for from_module in imports:
        rec = lookup_coverage(from_module, coverage, norm_map, aliases)
        if rec:
            crate_votes[rec["synta_crate"]] += 1

    if not crate_votes:
        return "synta-new"  # no existing imports → likely a new crate
    return max(crate_votes, key=crate_votes.get)


def run_analysis(
    manifest_path: Path,
    synta_dir: Path,
    rfcs_root: Path,
    synta_commit: str,
    synta_branch: str,
) -> dict:
    """Core analysis: returns a report dict."""

    # ── 1. Load manifest ──────────────────────────────────────────────────────
    manifest = json.loads(manifest_path.read_text())
    rfc_entries = manifest["rfcs"]

    # ── 2. Build synta coverage map ───────────────────────────────────────────
    coverage, norm_map = build_synta_coverage(synta_dir)
    aliases_path = Path(__file__).parent / "module-aliases.json"
    aliases = load_aliases(aliases_path)
    rejections_path = Path(__file__).parent / "rejections.json"
    rejections = load_rejections(rejections_path)
    approvals_path = Path(__file__).parent / "approvals.json"
    approvals = load_approvals(approvals_path)
    print(f"  Synta covers {len(coverage)} ASN.1 modules across "
          f"{len({v['synta_crate'] for v in coverage.values()})} crates "
          f"({len(aliases)} aliases, {len(rejections)} rejections, "
          f"{len(approvals)} approvals loaded).",
          file=sys.stderr)

    # ── 3. Build RFC obsolescence map ────────────────────────────────────────
    # rfc_num → list of RFC numbers it obsoletes
    obsoletes_map: dict[int, list[int]] = {}
    # rfc_num → set of RFC numbers that obsolete it
    obsoleted_by: dict[int, list[int]] = defaultdict(list)

    # Only read head of each RFC file (saves time); cached per RFC number
    rfc_head_cache: dict[int | None, str] = {}

    def get_rfc_head(rfc_num: int | None, rfc_file: str) -> str:
        if rfc_num in rfc_head_cache:
            return rfc_head_cache[rfc_num]
        path = rfcs_root / rfc_file
        try:
            text = path.read_text(errors="replace")
            head = text[:4000]
        except OSError:
            head = ""
        rfc_head_cache[rfc_num] = head
        return head

    # Pre-pass: collect obsoletes relationships
    for entry in rfc_entries:
        rfc_num = entry["rfc"]
        if not rfc_num:
            continue
        head = get_rfc_head(rfc_num, entry["file"])
        obs = _rfc_obsoletes(head)
        if obs:
            obsoletes_map[rfc_num] = obs
            for o in obs:
                obsoleted_by[o].append(rfc_num)

    # ── 4. Classify each module ───────────────────────────────────────────────
    covered_records:    list[dict] = []
    missing_records:    list[dict] = []
    ops_mib_records:    list[dict] = []
    superseded_records: list[dict] = []
    partial_records:    list[dict] = []
    rejected_records:   list[dict] = []

    total_modules = sum(len(e["modules"]) for e in rfc_entries)
    processed = 0

    for entry in rfc_entries:
        rfc_num  = entry["rfc"]
        area     = entry["area"]
        rfc_file = entry["file"]
        head     = get_rfc_head(rfc_num, rfc_file)
        status   = _rfc_status(head)

        for module_name in entry["modules"]:
            processed += 1

            # Quick out-of-scope check
            pre = classify_module(module_name, area)
            if pre == "ops-mib":
                ops_mib_records.append({
                    "module": module_name,
                    "rfc": rfc_num,
                    "file": rfc_file,
                    "area": area,
                })
                continue

            # Superseded check
            if rfc_num and rfc_num in obsoleted_by:
                superseded_by = obsoleted_by[rfc_num]
                superseded_records.append({
                    "module": module_name,
                    "rfc": rfc_num,
                    "file": rfc_file,
                    "area": area,
                    "superseded_by_rfcs": superseded_by,
                })
                continue

            # Coverage check
            rec = lookup_coverage(module_name, coverage, norm_map, aliases)
            if rec:
                covered_records.append({
                    "module": module_name,
                    "rfc": rfc_num,
                    "file": rfc_file,
                    "area": area,
                    "synta_crate":  rec["synta_crate"],
                    "synta_schema": rec["schema_file"],
                    "synta_module": rec["module"],
                    "matched_via":  rec.get("matched_via", "exact"),
                })
                continue

            # Rejection check — suppress from missing/partial if a decision was recorded
            if module_name in rejections:
                rej = rejections[module_name]
                rejected_records.append({
                    "module":             module_name,
                    "rfc":                rfc_num,
                    "file":               rfc_file,
                    "area":               area,
                    "rejection_status":   rej.get("status", "deferred"),
                    "rejection_reason":   rej.get("reason", ""),
                    "rejection_decided":  rej.get("decided", ""),
                })
                continue

            # --- Missing or partial ---
            # Try to extract IMPORTS from the RFC text
            try:
                full_text = (rfcs_root / rfc_file).read_text(errors="replace")
                module_text = _extract_asn1_module_text(full_text, module_name) or ""
            except OSError:
                module_text = ""

            imports = extract_imports(module_text) if module_text else {}

            imports_covered: list[str] = []
            imports_missing: list[str] = []
            for from_mod in imports:
                if lookup_coverage(from_mod, coverage, norm_map, aliases):
                    imports_covered.append(from_mod)
                else:
                    imports_missing.append(from_mod)

            priority = score_module(
                area, rfc_num, status,
                len(imports_covered), len(imports_missing),
            )

            # Partial: any type names from this module appear in synta source?
            is_partial = False
            if module_text:
                # Grab a few type names from the module and grep synta
                type_names = re.findall(r"^([A-Z][A-Za-z0-9-]+)\s*::=", module_text, re.MULTILINE)[:5]
                if type_names:
                    synta_src = " ".join(
                        p.read_text(errors="replace")
                        for p in synta_dir.rglob("*.rs")
                        if p.is_file() and not str(p).endswith("_generated.rs")
                    )
                    if any(t in synta_src for t in type_names):
                        is_partial = True

            # Suggest synta crate
            suggested_crate = synta_crate_for_imports(module_name, imports, coverage, norm_map, aliases)
            if suggested_crate == "synta-new":
                # Fallback heuristics from area
                area_to_crate = {
                    "security":     "synta-certificate",
                    "applications": "synta-new",
                    "internet":     "synta-new",
                    "routing":      "synta-new",
                    "realtime":     "synta-new",
                    "transport":    "synta-new",
                }
                suggested_crate = area_to_crate.get(area, "synta-new")

            # Schema file path (exists if asn1-extractor has run)
            schema_file = f"schemas/{area}/{module_name}.asn1"
            schema_exists = (rfcs_root / schema_file).exists()

            decision = None
            if module_name in approvals:
                decision = {"status": "approved", **approvals[module_name]}

            record = {
                "module":               module_name,
                "rfc":                  rfc_num,
                "rfc_file":             rfc_file,
                "schema_file":          schema_file if schema_exists else None,
                "area":                 area,
                "rfc_status":           status,
                "priority":             priority,
                "status":               "partial" if is_partial else "missing",
                "decision":             decision,
                "imports": {
                    "covered": imports_covered,
                    "missing": imports_missing,
                },
                "suggested_synta_crate": suggested_crate,
                "notes": _build_notes(area, rfc_num, status, imports_missing, is_partial),
            }

            if is_partial:
                partial_records.append(record)
            else:
                missing_records.append(record)

    # Sort missing by priority descending
    missing_records.sort(key=lambda r: -r["priority"])
    partial_records.sort(key=lambda r: -r["priority"])

    approved_count = sum(1 for r in missing_records + partial_records
                         if r.get("decision") and r["decision"]["status"] == "approved")

    print(f"  Classified {processed} modules:", file=sys.stderr)
    print(f"    covered={len(covered_records)}, missing={len(missing_records)}, "
          f"partial={len(partial_records)}, superseded={len(superseded_records)}, "
          f"ops-mib={len(ops_mib_records)}, rejected={len(rejected_records)}, "
          f"approved={approved_count}", file=sys.stderr)

    return {
        "meta": {
            "generated":      datetime.now(timezone.utc).isoformat(),
            "synta_dir":      str(synta_dir),
            "synta_commit":   synta_commit,
            "synta_branch":   synta_branch,
            "manifest_path":  str(manifest_path),
            "rfcs_scanned":   manifest["meta"]["rfcs_scanned"],
            "rfcs_with_asn1": manifest["meta"]["rfcs_with_asn1"],
            "total_modules":  total_modules,
            "counts": {
                "covered":    len(covered_records),
                "missing":    len(missing_records),
                "partial":    len(partial_records),
                "superseded": len(superseded_records),
                "ops_mib":    len(ops_mib_records),
                "rejected":   len(rejected_records),
                "approved":   approved_count,
            },
        },
        "covered":    covered_records,
        "missing":    missing_records,
        "partial":    partial_records,
        "superseded": superseded_records,
        "ops_mib":    ops_mib_records,
        "rejected":   rejected_records,
    }


def _build_notes(area, rfc_num, status, imports_missing, is_partial):
    parts = []
    if is_partial:
        parts.append("Some types already implemented in synta source")
    if imports_missing:
        parts.append(f"Blocked by {len(imports_missing)} missing import(s): "
                     + ", ".join(imports_missing[:3])
                     + ("…" if len(imports_missing) > 3 else ""))
    if status == "HISTORIC":
        parts.append("RFC is Historic — low priority")
    if rfc_num and rfc_num >= 8000:
        parts.append("Recent RFC (≥8000)")
    return "; ".join(parts) if parts else ""


# ── State management and diff ─────────────────────────────────────────────────

def load_latest_state(states_dir: Path) -> dict | None:
    """Load the most recent state snapshot, or None if none exist."""
    if not states_dir.is_dir():
        return None
    snapshots = sorted(states_dir.glob("*.json"))
    if not snapshots:
        return None
    return json.loads(snapshots[-1].read_text())


def make_state_snapshot(report: dict) -> dict:
    """Distil a report into a compact state snapshot for diffing."""
    return {
        "timestamp":       report["meta"]["generated"],
        "synta_commit":    report["meta"]["synta_commit"],
        "synta_branch":    report["meta"]["synta_branch"],
        "counts":          report["meta"]["counts"],
        "covered_modules": sorted(r["module"] for r in report["covered"]),
        "missing_modules": sorted(r["module"] for r in report["missing"]),
        "partial_modules": sorted(r["module"] for r in report["partial"]),
        "rejected_modules": sorted(r["module"] for r in report["rejected"]),
        "approved_modules": sorted(
            r["module"] for r in report.get("missing", []) + report.get("partial", [])
            if r.get("decision") and r["decision"]["status"] == "approved"
        ),
    }


def compute_diff(prev: dict, curr: dict) -> dict:
    prev_missing   = set(prev.get("missing_modules", []))
    prev_covered   = set(prev.get("covered_modules", []))
    prev_rejected  = set(prev.get("rejected_modules", []))
    curr_missing   = set(curr.get("missing_modules", []))
    curr_covered   = set(curr.get("covered_modules", []))
    curr_rejected  = set(curr.get("rejected_modules", []))

    return {
        "synta_commit_prev":  prev.get("synta_commit"),
        "synta_commit_curr":  curr.get("synta_commit"),
        "synta_branch_prev":  prev.get("synta_branch"),
        "synta_branch_curr":  curr.get("synta_branch"),
        "timestamp_prev":     prev.get("timestamp"),
        "timestamp_curr":     curr.get("timestamp"),
        "newly_covered":      sorted(prev_missing & curr_covered),   # was missing, now covered
        "newly_missing":      sorted(curr_missing - prev_missing),   # new gaps appeared
        "newly_partial":      sorted(
            set(curr.get("partial_modules", [])) - set(prev.get("partial_modules", []))
        ),
        "newly_rejected":     sorted(curr_rejected - prev_rejected),
        "rejection_lifted":   sorted(prev_rejected - curr_rejected),
        "newly_approved":     sorted(
            set(curr.get("approved_modules", [])) - set(prev.get("approved_modules", []))
        ),
        "approval_lifted":    sorted(
            set(prev.get("approved_modules", [])) - set(curr.get("approved_modules", []))
        ),
        "counts_prev":        prev.get("counts", {}),
        "counts_curr":        curr.get("counts", {}),
    }


# ── Report writers ────────────────────────────────────────────────────────────

def write_summary_md(report: dict, diff: dict | None, out_path: Path) -> None:
    meta   = report["meta"]
    counts = meta["counts"]
    missing = report["missing"]
    covered = report["covered"]
    rejected = report.get("rejected", [])

    lines = [
        "# Synta ASN.1 Gap Report",
        "",
        f"**Generated:** {meta['generated']}  ",
        f"**Synta:** `{meta['synta_branch']}` @ `{meta['synta_commit']}`  ",
        f"**RFCs scanned:** {meta['rfcs_scanned']} "
        f"({meta['rfcs_with_asn1']} with ASN.1, {meta['total_modules']} modules total)",
        "",
        "## Coverage summary",
        "",
        "| Status | Modules |",
        "|--------|---------|",
        f"| Covered in synta       | {counts['covered']:5d} |",
        f"| Approved (pending impl)| {counts.get('approved', 0):5d} |",
        f"| Missing (not in synta) | {counts['missing']:5d} |",
        f"| Partial                | {counts['partial']:5d} |",
        f"| Superseded by newer RFC| {counts['superseded']:5d} |",
        f"| Out-of-scope (MIBs)    | {counts['ops_mib']:5d} |",
        f"| Rejected (won't implement) | {counts.get('rejected', 0):5d} |",
        "",
    ]

    # Diff section
    has_diff = diff and (diff["newly_covered"] or diff["newly_missing"]
                         or diff.get("newly_rejected") or diff.get("rejection_lifted"))
    if has_diff:
        lines += [
            "## Changes since previous run",
            "",
            f"Previous: `{diff['synta_branch_prev']}` @ `{diff['synta_commit_prev']}`",
            "",
        ]
        if diff["newly_covered"]:
            lines.append(f"**Newly covered** ({len(diff['newly_covered'])}):")
            for m in diff["newly_covered"]:
                lines.append(f"  - `{m}`")
            lines.append("")
        if diff["newly_missing"]:
            lines.append(f"**New gaps detected** ({len(diff['newly_missing'])}):")
            for m in diff["newly_missing"]:
                lines.append(f"  - `{m}`")
            lines.append("")
        if diff.get("newly_rejected"):
            lines.append(f"**Newly rejected** ({len(diff['newly_rejected'])}):")
            for m in diff["newly_rejected"]:
                lines.append(f"  - `{m}`")
            lines.append("")
        if diff.get("rejection_lifted"):
            lines.append(f"**Rejection lifted** ({len(diff['rejection_lifted'])}):")
            for m in diff["rejection_lifted"]:
                lines.append(f"  - `{m}`")
            lines.append("")

    # Top missing
    lines += [
        "## Top missing modules (by priority)",
        "",
        "| Priority | Module | RFC | Area | Imports OK | Suggested crate |",
        "|----------|--------|-----|------|------------|-----------------|",
    ]
    for r in missing[:30]:
        imp_ok = "✓" if not r["imports"]["missing"] else f"✗ ({len(r['imports']['missing'])} missing)"
        rfc_str = str(r["rfc"]) if r["rfc"] else "—"
        lines.append(
            f"| {r['priority']:3d} | `{r['module']}` | {rfc_str} | {r['area']} "
            f"| {imp_ok} | `{r['suggested_synta_crate']}` |"
        )
    if len(missing) > 30:
        lines.append(f"\n*… and {len(missing) - 30} more (see missing.json)*")
    lines.append("")

    # Dependency layer section (modules with all imports satisfied)
    ready = [r for r in missing if not r["imports"]["missing"]]
    blocked = [r for r in missing if r["imports"]["missing"]]
    lines += [
        "## Implementation order",
        "",
        f"**Ready to implement** (all imports satisfied): {len(ready)} modules  ",
        f"**Blocked** (needs dependency first): {len(blocked)} modules",
        "",
    ]
    if ready:
        lines.append("Top 10 ready to implement:")
        for r in ready[:10]:
            lines.append(f"  - `{r['module']}` (RFC {r['rfc']}, priority {r['priority']})")
        lines.append("")

    # By-area breakdown
    from collections import Counter
    area_counts = Counter(r["area"] for r in missing)
    lines += [
        "## Missing modules by technology area",
        "",
        "| Area | Missing |",
        "|------|---------|",
    ]
    for area, count in sorted(area_counts.items(), key=lambda x: -x[1]):
        lines.append(f"| {area} | {count} |")
    lines.append("")

    # Covered
    lines += [
        "## Already covered in synta",
        "",
        "| Module | RFC | Synta crate | Schema file |",
        "|--------|-----|-------------|-------------|",
    ]
    for r in sorted(covered, key=lambda x: x.get("rfc") or 0):
        rfc_str = str(r["rfc"]) if r["rfc"] else "—"
        lines.append(
            f"| `{r['module']}` | {rfc_str} | `{r['synta_crate']}` | `{r['synta_schema']}` |"
        )
    lines.append("")

    # Approved
    approved_records = [
        r for r in report.get("missing", []) + report.get("partial", [])
        if r.get("decision") and r["decision"]["status"] == "approved"
    ]
    if approved_records:
        approved_records.sort(key=lambda r: (-r["priority"], r["module"]))
        lines += [
            "## Approved for implementation",
            "",
            "These modules have been explicitly approved; they remain in the "
            "missing/partial work queue and their task files are ready for the "
            "synta-implementer agent.",
            "",
            "| Priority | Module | RFC | Crate | Approved | Reason |",
            "|----------|--------|-----|-------|----------|--------|",
        ]
        for r in approved_records:
            rfc_str = str(r["rfc"]) if r["rfc"] else "—"
            dec = r["decision"]
            reason = dec.get("reason", "").replace("|", "\\|")
            lines.append(
                f"| {r['priority']:3d} | `{r['module']}` | {rfc_str} "
                f"| `{r['suggested_synta_crate']}` "
                f"| {dec.get('decided', '—')} | {reason} |"
            )
        lines.append("")

    # Rejected
    if rejected:
        lines += [
            "## Rejected modules",
            "",
            "These modules have explicit rejection decisions recorded in "
            "`scripts/rejections.json` and are excluded from missing/partial reports.",
            "",
            "| Module | RFC | Status | Decided | Reason |",
            "|--------|-----|--------|---------|--------|",
        ]
        for r in sorted(rejected, key=lambda x: x.get("rfc") or 0):
            rfc_str = str(r["rfc"]) if r["rfc"] else "—"
            reason = r.get("rejection_reason", "").replace("|", "\\|")
            lines.append(
                f"| `{r['module']}` | {rfc_str} | `{r['rejection_status']}` "
                f"| {r.get('rejection_decided', '—')} | {reason} |"
            )
        lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")


def _snake(name: str) -> str:
    """Convert a module name to a snake_case Rust file stem."""
    s = re.sub(r"[-\s]+", "_", name)
    s = re.sub(r"([a-z])([A-Z])", r"\1_\2", s)
    return s.lower()


def _imports_table(imports: dict, coverage: dict, norm_map: dict,
                   aliases: dict[str, str] | None = None) -> list[str]:
    """Render an IMPORTS resolution table as Markdown rows."""
    rows = []
    for from_module, types in imports.items():
        rec = lookup_coverage(from_module, coverage, norm_map, aliases)
        if rec:
            via = rec.get("matched_via", "exact")
            suffix = f" *(via alias → `{rec['module']}`)*" if via == "alias" else ""
            crate = f"`{rec['synta_crate']}`{suffix}"
        else:
            crate = "**MISSING**"
        types_str = ", ".join(f"`{t}`" for t in types[:4])
        if len(types) > 4:
            types_str += f" (+{len(types) - 4} more)"
        rows.append(f"| {types_str} | `{from_module}` | {crate} |")
    return rows


def write_task_file(rec: dict, tasks_dir: Path,
                    coverage: dict, norm_map: dict,
                    covered_modules: set[str],
                    aliases: dict[str, str] | None = None) -> Path:
    """
    Write a self-contained implementation task file for one missing module.
    Returns the path written.
    """
    module   = rec["module"]
    rfc      = rec["rfc"]
    rfc_file = rec["rfc_file"]
    area     = rec["area"]
    crate    = rec["suggested_synta_crate"]
    priority = rec["priority"]
    status   = rec["status"]
    imports  = rec["imports"]
    schema   = rec["schema_file"]
    notes    = rec["notes"]

    is_new_crate  = crate == "synta-new"
    is_blocked    = bool(imports["missing"])
    snake_name    = _snake(module)
    generated_rs  = f"{snake_name}_generated.rs"

    lines = [
        f"# Task: implement `{module}` in synta",
        "",
        f"**Status:** {status}  ",
        f"**Priority:** {priority}  ",
        f"**RFC:** {rfc} (`{rfc_file}`)  " if rfc else "**RFC:** unknown  ",
        f"**Area:** {area}  ",
        f"**Target crate:** `{crate}`  ",
    ]

    if is_blocked:
        lines += [
            "",
            "> **BLOCKED** — implement these missing dependencies first:",
            *[f"> - `{m}`" for m in imports["missing"]],
        ]

    if notes:
        lines += ["", f"*{notes}*"]

    # Source location
    lines += [
        "",
        "## 1. Source",
        "",
        f"The ASN.1 module is in `{rfc_file}`.",
    ]
    if schema:
        lines += [
            f"A pre-extracted copy is at `{schema}`.",
            "",
            "Use the pre-extracted copy as the schema source if it exists; "
            "otherwise extract the `DEFINITIONS … BEGIN … END` block manually "
            "from the RFC text.",
        ]
    else:
        lines += [
            "",
            "The `asn1-extractor` agent has not yet run for this RFC. Extract "
            f"the `{module} … DEFINITIONS … BEGIN … END` block from `{rfc_file}` "
            "manually (the module name appears within a few lines of the "
            "`DEFINITIONS` keyword).",
        ]

    # IMPORTS
    if imports["covered"] or imports["missing"]:
        lines += [
            "",
            "## 2. IMPORTS",
            "",
            "| Imported types | From module | Synta crate |",
            "|----------------|-------------|-------------|",
        ]
        all_imports = {**{m: [] for m in imports["covered"]},
                       **{m: [] for m in imports["missing"]}}
        # Rebuild full import details from coverage
        lines += _imports_table(all_imports, coverage, norm_map, aliases)
        if imports["missing"]:
            lines += [
                "",
                "Modules marked **MISSING** must be implemented before this task. "
                "Find their task files in `gap-report/tasks/` and complete them first.",
            ]
    else:
        lines += ["", "## 2. IMPORTS", "", "No IMPORTS — this module is self-contained."]

    # Implementation steps
    lines += ["", "## 3. Implementation steps", ""]

    if is_new_crate:
        tech = area  # rough guess at crate suffix
        new_crate = f"synta-{tech}"
        lines += [
            f"This module requires a **new crate** `{new_crate}` "
            "(no existing synta crate covers this area).",
            "",
            "### 3a. Scaffold the new crate",
            "",
            "```",
            f"mkdir -p /path/to/synta/{new_crate}/src",
            f"mkdir -p /path/to/synta/{new_crate}/asn1",
            "```",
            "",
            f"Model `Cargo.toml` and `build.rs` on `synta-krb5` (the simplest "
            "multi-schema crate). Add the new crate to the workspace `members` "
            "list in the root `Cargo.toml`.",
            "",
            "Then continue with step 3b using the new crate directory.",
            "",
            "### 3b. Add the schema and wire code generation",
        ]
    else:
        lines += [
            f"Add to the **existing** `{crate}` crate.",
            "",
            "### 3a. Copy the schema",
        ]

    synta_schema_path = f"synta/asn1/{module}.asn1"
    lines += [
        "",
        f"Copy (or symlink) the extracted schema to `{synta_schema_path}`.",
        "",
        "### 3b. Wire code generation in `build.rs`",
        "",
        f"Open `{crate}/build.rs` and add an entry following the existing pattern:",
        "",
        "```rust",
        f'println!("cargo:rerun-if-changed={{}}", asn1_dir.join("{module}.asn1").display());',
        "```",
        "",
        "Then add the schema to the `schemas` slice:",
        "",
        "```rust",
        f'("{module}.asn1", "{generated_rs}"),',
        "```",
        "",
        "### 3c. Include generated types in `lib.rs`",
        "",
        f"In `{crate}/src/lib.rs` (or the appropriate sub-module), add:",
        "",
        "```rust",
        f'include!(concat!(env!("OUT_DIR"), "/{generated_rs}"));',
        "```",
        "",
        "### 3d. Resolve IMPORT type paths",
        "",
        "If the generated code references types from another synta crate, ensure "
        "that crate is listed in `Cargo.toml` and that `build.rs` rewrites the "
        "imported module name to the correct Rust path "
        "(see `imported_type_lifetimes` in `CodeGenConfig`).",
        "",
        "### 3e. Build",
        "",
        "```bash",
        f"cargo build -p {crate}",
        "```",
        "",
        "Fix any compilation errors. Common issues:",
        "- Missing lifetime `'a` on borrowed types → add to `imported_type_lifetimes`.",
        "- Unresolved import → verify the FROM module name matches the synta coverage map.",
        "",
        "### 3f. Add a roundtrip test",
        "",
        "```rust",
        "#[test]",
        f"fn roundtrip_{snake_name}() {{",
        "    // Use a DER example from the RFC appendix or construct a minimal valid value.",
        f"    // let der: &[u8] = &[/* ... */];",
        f"    // let parsed = {module}::decode(der).unwrap();",
        f"    // assert_eq!(der, parsed.encode_to_vec().unwrap().as_slice());",
        "    todo!(\"add DER example from RFC {}\");".format(rfc or "text"),
        "}",
        "```",
        "",
        "### 3g. Run tests",
        "",
        "```bash",
        f"cargo test -p {crate}",
        "```",
    ]

    # Done
    lines += [
        "",
        "## 4. Mark as done",
        "",
        "After all tests pass, update `gap-report/missing.json`:",
        "set `\"status\": \"implemented\"` on the entry for `{module}`.".format(module=module),
        "Record the git commit hash in `\"synta_commit\"` on the same entry.",
    ]

    out_path = tasks_dir / f"{module}.md"
    out_path.write_text("\n".join(lines), encoding="utf-8")
    return out_path


def _topo_sort(records: list[dict], covered_modules: set[str]) -> list[dict]:
    """
    Return records in topological order: modules with all imports satisfied
    (considering both synta coverage AND earlier records in the sorted list)
    come first.  Within each layer, preserve priority ordering.
    """
    remaining = list(records)   # already priority-sorted
    result: list[dict] = []
    satisfied: set[str] = set(covered_modules)

    max_passes = len(remaining) + 1
    for _ in range(max_passes):
        if not remaining:
            break
        ready = [r for r in remaining if all(m in satisfied for m in r["imports"]["missing"])]
        if not ready:
            # No progress possible; append the rest in priority order (blocked)
            result.extend(remaining)
            break
        result.extend(ready)
        for r in ready:
            satisfied.add(r["module"])
            remaining.remove(r)

    return result


def write_batch_file(crate: str, records: list[dict],
                     tasks_dir: Path, covered_modules: set[str]) -> None:
    """Write a per-crate batch instruction file listing tasks in dependency order."""
    ordered = _topo_sort(records, covered_modules)
    ready   = [r for r in ordered if not r["imports"]["missing"]]
    blocked = [r for r in ordered if r["imports"]["missing"]]

    lines = [
        f"# Batch task: implement missing modules in `{crate}`",
        "",
        f"**{len(ordered)} modules** to implement, in dependency order.",
        f"**{len(ready)} ready** (no blocked imports) · "
        f"**{len(blocked)} blocked** (need dependencies first).",
        "",
        "Work through this list top-to-bottom. Each module's detailed task file",
        "is in `gap-report/tasks/<ModuleName>.md`.",
        "",
        "---",
        "",
        "## Ready to implement (no blocked imports)",
        "",
    ]

    if ready:
        lines += [
            "| Priority | Module | RFC | Task file |",
            "|----------|--------|-----|-----------|",
        ]
        for r in ready:
            rfc_str = str(r["rfc"]) if r["rfc"] else "—"
            lines.append(
                f"| {r['priority']:3d} | `{r['module']}` | {rfc_str} "
                f"| [`{r['module']}.md`]({r['module']}.md) |"
            )
    else:
        lines.append("*(none — all modules in this crate have blocked imports)*")

    lines += ["", "---", "", "## Blocked (implement dependencies first)", ""]

    if blocked:
        lines += [
            "| Priority | Module | RFC | Blocked on | Task file |",
            "|----------|--------|-----|------------|-----------|",
        ]
        for r in blocked:
            rfc_str = str(r["rfc"]) if r["rfc"] else "—"
            blocked_on = ", ".join(f"`{m}`" for m in r["imports"]["missing"][:2])
            if len(r["imports"]["missing"]) > 2:
                blocked_on += " …"
            lines.append(
                f"| {r['priority']:3d} | `{r['module']}` | {rfc_str} "
                f"| {blocked_on} | [`{r['module']}.md`]({r['module']}.md) |"
            )
    else:
        lines.append("*(none)*")

    lines += [
        "",
        "---",
        "",
        "## Implementation notes",
        "",
        f"- All modules in this batch target the `{crate}` crate.",
        "- See individual task files for per-module steps.",
        "- Run `cargo test -p {crate}` after each module.".format(crate=crate),
        "- Update `gap-report/missing.json` status after each successful implementation.",
    ]

    (tasks_dir / f"batch-{crate}.md").write_text("\n".join(lines), encoding="utf-8")


def write_task_index(all_records: list[dict], tasks_dir: Path,
                     synta_meta: dict) -> None:
    """Write tasks/README.md — the entry point for the synta-implementer agent."""
    from collections import Counter
    crate_counts = Counter(r["suggested_synta_crate"] for r in all_records)
    ready   = [r for r in all_records if not r["imports"]["missing"]]
    blocked = [r for r in all_records if r["imports"]["missing"]]

    lines = [
        "# Synta implementer task index",
        "",
        f"Generated: {synta_meta['generated']}  ",
        f"Synta: `{synta_meta['synta_branch']}` @ `{synta_meta['synta_commit']}`",
        "",
        "This directory contains one task file per missing ASN.1 module and one",
        "batch file per target synta crate.",
        "",
        "**Start here:** pick a batch file for the crate you want to work on,",
        "or pick individual task files by priority below.",
        "",
        "## By crate (batch files)",
        "",
        "| Crate | Modules | Batch file |",
        "|-------|---------|------------|",
    ]
    for crate, count in sorted(crate_counts.items(), key=lambda x: -x[1]):
        lines.append(f"| `{crate}` | {count} | [batch-{crate}.md](batch-{crate}.md) |")

    lines += [
        "",
        "## By priority (top 20 ready to implement)",
        "",
        "| Priority | Module | RFC | Crate | Task |",
        "|----------|--------|-----|-------|------|",
    ]
    for r in ready[:20]:
        rfc_str = str(r["rfc"]) if r["rfc"] else "—"
        lines.append(
            f"| {r['priority']:3d} | `{r['module']}` | {rfc_str} "
            f"| `{r['suggested_synta_crate']}` | [{r['module']}.md]({r['module']}.md) |"
        )
    if len(ready) > 20:
        lines.append(f"\n*… and {len(ready) - 20} more ready modules (see batch files)*")

    lines += [
        "",
        "## Summary",
        "",
        f"- **{len(ready)}** modules ready to implement (all imports satisfied)",
        f"- **{len(blocked)}** modules blocked on missing dependencies",
        f"- **{len(all_records)}** total missing modules",
    ]

    (tasks_dir / "README.md").write_text("\n".join(lines), encoding="utf-8")


def write_task_files(report: dict, rfcs_root: Path, out_dir: Path,
                     coverage: dict, norm_map: dict,
                     aliases: dict[str, str] | None = None) -> None:
    """Generate gap-report/tasks/ — per-module and per-crate instruction files."""
    tasks_dir = out_dir / "tasks"
    tasks_dir.mkdir(parents=True, exist_ok=True)

    all_records = report["missing"] + report["partial"]
    covered_modules = {r["module"] for r in report["covered"]}

    # Per-module task files
    for rec in all_records:
        write_task_file(rec, tasks_dir, coverage, norm_map, covered_modules, aliases)

    # Per-crate batch files
    from collections import defaultdict
    by_crate: dict[str, list[dict]] = defaultdict(list)
    for rec in all_records:
        by_crate[rec["suggested_synta_crate"]].append(rec)

    for crate, records in by_crate.items():
        records.sort(key=lambda r: -r["priority"])
        write_batch_file(crate, records, tasks_dir, covered_modules)

    # Index
    all_records_sorted = sorted(all_records, key=lambda r: -r["priority"])
    write_task_index(all_records_sorted, tasks_dir, report["meta"])

    print(f"  Task files: {len(all_records)} module tasks + "
          f"{len(by_crate)} batch files → {tasks_dir}", file=sys.stderr)


def write_reports(report: dict, diff: dict | None, out_dir: Path,
                  state: dict, states_dir: Path, synta_commit: str,
                  coverage: dict, norm_map: dict, rfcs_root: Path,
                  aliases: dict[str, str] | None = None) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    states_dir.mkdir(parents=True, exist_ok=True)

    # covered.json
    (out_dir / "covered.json").write_text(
        json.dumps(report["covered"], indent=2), encoding="utf-8"
    )
    # missing.json
    (out_dir / "missing.json").write_text(
        json.dumps(report["missing"], indent=2), encoding="utf-8"
    )
    # rejected.json
    (out_dir / "rejected.json").write_text(
        json.dumps(report.get("rejected", []), indent=2), encoding="utf-8"
    )
    # approved.json — missing/partial modules that have an approval decision
    approved_records = [
        r for r in report.get("missing", []) + report.get("partial", [])
        if r.get("decision") and r["decision"]["status"] == "approved"
    ]
    approved_records.sort(key=lambda r: (-r["priority"], r["module"]))
    (out_dir / "approved.json").write_text(
        json.dumps(approved_records, indent=2), encoding="utf-8"
    )
    # summary.md
    write_summary_md(report, diff, out_dir / "summary.md")
    # report.json (combined)
    (out_dir / "report.json").write_text(
        json.dumps(report, indent=2), encoding="utf-8"
    )
    # diff.json
    if diff:
        (out_dir / "diff.json").write_text(
            json.dumps(diff, indent=2), encoding="utf-8"
        )

    # Task files for synta-implementer agent
    write_task_files(report, rfcs_root, out_dir, coverage, norm_map, aliases)

    # State snapshot
    ts = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    short_commit = synta_commit[:12] if len(synta_commit) >= 12 else synta_commit
    snap_path = states_dir / f"{ts}-{short_commit}.json"
    snap_path.write_text(json.dumps(state, indent=2), encoding="utf-8")
    print(f"  State snapshot: {snap_path}", file=sys.stderr)


# ── CLI entry point ───────────────────────────────────────────────────────────

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--manifest",   default="asn1-manifest.json")
    ap.add_argument("--synta-dir",  default="../synta",
                    help="Path to synta workspace (default: ../synta)")
    ap.add_argument("--synta-commit", default="",
                    help="Synta git commit hash (injected by shell script)")
    ap.add_argument("--synta-branch", default="main")
    ap.add_argument("--out-dir",    default="gap-report")
    args = ap.parse_args()

    rfcs_root  = Path.cwd()
    synta_dir  = (rfcs_root / args.synta_dir).resolve()
    manifest   = rfcs_root / args.manifest
    out_dir    = rfcs_root / args.out_dir
    states_dir = out_dir / "states"

    if not synta_dir.is_dir():
        sys.exit(f"ERROR: synta directory not found: {synta_dir}")
    if not manifest.exists():
        sys.exit(f"ERROR: manifest not found: {manifest}")

    print(f"Running gap analysis …", file=sys.stderr)
    print(f"  Manifest : {manifest}", file=sys.stderr)
    print(f"  Synta    : {synta_dir}", file=sys.stderr)

    synta_commit = args.synta_commit or "unknown"

    # Run
    coverage, norm_map = build_synta_coverage(synta_dir)
    aliases_path = Path(__file__).parent / "module-aliases.json"
    aliases = load_aliases(aliases_path)
    report = run_analysis(manifest, synta_dir, rfcs_root, synta_commit, args.synta_branch)

    # Diff
    prev_state = load_latest_state(states_dir)
    curr_state = make_state_snapshot(report)
    diff = compute_diff(prev_state, curr_state) if prev_state else None
    if diff:
        nc = len(diff["newly_covered"])
        nm = len(diff["newly_missing"])
        print(f"  Diff vs previous: +{nc} newly covered, +{nm} new gaps", file=sys.stderr)

    # Write
    write_reports(report, diff, out_dir, curr_state, states_dir, synta_commit,
                  coverage, norm_map, rfcs_root, aliases)
    print(f"\nReports written to {out_dir}/", file=sys.stderr)

    counts = report["meta"]["counts"]
    print(f"  covered={counts['covered']}  missing={counts['missing']}  "
          f"partial={counts['partial']}  superseded={counts['superseded']}  "
          f"ops-mib={counts['ops_mib']}  rejected={counts.get('rejected', 0)}", file=sys.stderr)


if __name__ == "__main__":
    main()
