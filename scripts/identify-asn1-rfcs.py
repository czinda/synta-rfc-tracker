#!/usr/bin/env python3
"""
identify-asn1-rfcs.py — Scan origin/ for RFCs containing ASN.1 module definitions.

Outputs asn1-manifest.json — structured input for a downstream agent that will
extract full ASN.1 schemas and organise them into per-technology-area folders.

Technology areas follow the classification at https://www.rfc-editor.org/retrieve/:
  applications, realtime, internet, ops, routing, security, transport

Usage:
  python3 scripts/identify-asn1-rfcs.py [--origin origin] [--output asn1-manifest.json]
"""

import argparse
import json
import os
import re
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

# ── Technology area keyword mapping (rfc-editor.org/retrieve/) ────────────────
# Matched against module names (upper-cased) + first 5 KB of RFC text.
AREA_KEYWORDS: dict[str, list[str]] = {
    "applications": [
        "IMAP", "LDAP", "MIME", "XMPP", "EPP", "IDNA", "SMTP", "POP3",
        "VCARD", "CALENDAR", "ICAL", "ACAP", "BEEP",
    ],
    "realtime": [
        "SIP", "SDP", "RTP", "RTSP", "VOIP", "MEGACO", "H323", "MGCP", "MSRP",
    ],
    "internet": [
        "DHCP", "DNS", "IPV4", "IPV6", "MIP", "MPLS", "NTP", "PWE3",
        "BOOTP", "PPP", "LLDP", "BRIDGE",
    ],
    "ops": [
        "MIB", "SNMP", "NETCONF", "RADIUS", "DIAMETER", "YANG", "CAPWAP",
        "SMI", "RMON", "AGENTX", "DISMAN",
    ],
    "routing": [
        "BGP", "OSPF", "ISIS", "LDP", "PIM", "RSVP", "VRRP", "BABEL", "RIP",
    ],
    "security": [
        "PKIX", "TLS", "SSL", "KERBEROS", "KRB", "SSH", "DKIM", "PGP",
        "PEM", "IKE", "CMS", "OCSP", "CRL", "X509", "CERTIFICATE",
        "SMIME", "PKCS", "IPSEC", "SAML", "OAUTH", "GSSAPI", "GSS-API",
    ],
    "transport": [
        "SCTP", "DCCP", "QUIC", "ROHC", "HTTP", "WEBRTC", "NAT64", "MPTCP",
    ],
}

# ── Regex to locate DEFINITIONS keyword lines ─────────────────────────────────
# Matches any variant of:
#   [<Name>] DEFINITIONS [EXPLICIT|IMPLICIT|AUTOMATIC TAGS] ::= [BEGIN]
_DEFS_RE = re.compile(
    r"DEFINITIONS"
    r"(?:\s+(?:EXPLICIT|IMPLICIT|AUTOMATIC)\s+TAGS)?"
    r"\s*::=",
)

# A valid ASN.1 module identifier: starts uppercase, contains at least one
# uppercase letter, may include digits and hyphens, at least 3 chars.
_IDENT_RE = re.compile(r"^([A-Za-z][A-Za-z0-9-]{2,})$")

# Tokens we must never accept as module names
_STOPWORDS = frozenset({
    "END", "BEGIN", "FROM", "IMPORTS", "EXPORTS", "DEFINITIONS",
    "EXPLICIT", "IMPLICIT", "AUTOMATIC", "TAGS", "MODULE",
    "The", "This", "Note", "For", "All", "See", "RFC",
})


def _extract_name_from_line(line: str) -> str | None:
    """
    Try to extract an ASN.1 module name from a line that contains DEFINITIONS.
    Handles: '<Name> [{OID}] DEFINITIONS …' (name + optional OID on same line).
    """
    # Strip leading whitespace / closing brace (Kerberos style: '} DEFINITIONS')
    stripped = line.lstrip().lstrip("}").lstrip()
    m = re.match(r"([A-Za-z][A-Za-z0-9-]{2,})\s*(?:\{[^}]*\})?\s*DEFINITIONS", stripped)
    if m:
        name = m.group(1)
        if name not in _STOPWORDS:
            return name
    return None


def _extract_name_lookback(lines: list[str], defs_idx: int) -> str | None:
    """
    Look back up to 25 lines from a DEFINITIONS line to find the module name.
    The name is the first line (going backward) that:
      - is not blank
      - does not start with '{' '}' '--' or a digit
      - contains a word that matches an ASN.1 identifier
    """
    for j in range(defs_idx - 1, max(-1, defs_idx - 25), -1):
        raw = lines[j]
        stripped = raw.strip()

        if not stripped:
            continue
        # Skip OID/comment lines
        if stripped[0] in ("{", "}", "-") or stripped[0].isdigit():
            continue
        # Skip iso( continuation lines
        if re.match(r"iso\(|identified-|member-body|dod\(", stripped, re.I):
            continue

        # Extract first whitespace-delimited token
        first_token = stripped.split()[0].rstrip(",;{")
        if _IDENT_RE.match(first_token) and first_token not in _STOPWORDS:
            return first_token
        # Stop if we hit obvious prose (line contains sentence-ending punctuation
        # or common prose starters)
        if stripped.endswith(".") or stripped.endswith(":"):
            break
    return None


def find_asn1_modules(text: str) -> list[str]:
    """Return deduplicated list of ASN.1 module names found in RFC text."""
    lines = text.splitlines()
    modules: list[str] = []
    seen: set[str] = set()

    for i, line in enumerate(lines):
        if not _DEFS_RE.search(line):
            continue

        # 1. Try name on the same DEFINITIONS line
        name = _extract_name_from_line(line)

        # 2. Fall back to looking back through preceding lines
        if not name:
            name = _extract_name_lookback(lines, i)

        if name and name not in seen:
            modules.append(name)
            seen.add(name)

    return modules


def _classify_area(module_names: list[str], header: str) -> str:
    """Map module names + RFC header text to a technology area."""
    probe = " ".join(module_names).upper() + " " + header.upper()
    scores: dict[str, int] = {}
    for area, keywords in AREA_KEYWORDS.items():
        hits = sum(1 for kw in keywords if kw in probe)
        if hits:
            scores[area] = hits
    return max(scores, key=scores.get) if scores else "uncategorized"


def scan_file(args: tuple[Path, Path]) -> dict | None:
    """
    Scan one RFC text file for ASN.1 module definitions.
    Returns a record dict or None if no ASN.1 found.
    Designed to run in a worker process (no shared state).
    """
    path, repo_root = args
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None

    # Quick pre-filter avoids overhead on the majority of files
    if "DEFINITIONS" not in text or "::=" not in text:
        return None

    modules = find_asn1_modules(text)
    if not modules:
        return None

    stem = path.stem  # e.g. "rfc2459"
    rfc_num: int | None = (
        int(stem[3:]) if stem.startswith("rfc") and stem[3:].isdigit() else None
    )

    return {
        "rfc": rfc_num,
        "file": str(path.relative_to(repo_root)),   # e.g. "origin/rfc2459.txt"
        "modules": modules,
        "module_count": len(modules),
        "area": _classify_area(modules, text[:5000]),
        "status": "pending",                          # marks entry for agent processing
    }


def main() -> None:
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    ap.add_argument(
        "--origin", default="origin",
        help="RFC mirror directory relative to CWD (default: origin)",
    )
    ap.add_argument(
        "--output", default="asn1-manifest.json",
        help="Output manifest path (default: asn1-manifest.json)",
    )
    ap.add_argument(
        "--workers", type=int, default=os.cpu_count() or 4,
        help="Parallel worker processes (default: CPU count)",
    )
    args = ap.parse_args()

    repo_root = Path.cwd()
    origin = (repo_root / args.origin).resolve()
    if not origin.is_dir():
        sys.exit(f"ERROR: origin directory not found: {origin}")

    # Collect only regular (non-symlink) .txt files to avoid duplicates
    # from the bcp/ fyi/ std/ symlink trees.
    files: list[Path] = sorted(
        p for p in origin.rglob("*.txt")
        if p.is_file() and not p.is_symlink()
    )
    total = len(files)
    print(f"Scanning {total} RFC text files in {origin} …", file=sys.stderr)

    results: list[dict] = []
    completed = 0
    work = [(f, repo_root) for f in files]

    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futs = {pool.submit(scan_file, item): item[0] for item in work}
        for fut in as_completed(futs):
            completed += 1
            if completed % 1000 == 0 or completed == total:
                print(f"  {completed}/{total} scanned …", file=sys.stderr)
            rec = fut.result()
            if rec:
                results.append(rec)

    results.sort(key=lambda r: (r["rfc"] or 0))
    area_counts = Counter(r["area"] for r in results)

    manifest = {
        "meta": {
            "generated": datetime.now(timezone.utc).isoformat(),
            "source": str(origin),
            "rfcs_scanned": total,
            "rfcs_with_asn1": len(results),
            "area_counts": dict(sorted(area_counts.items())),
            "agent_instructions": (
                "For each entry with status='pending': "
                "(1) open the RFC at 'file', "
                "(2) locate every ASN.1 module delimited by its DEFINITIONS/BEGIN … END block, "
                "(3) write each module verbatim as schemas/<area>/<ModuleName>.asn1 — "
                "the filename must exactly match the ASN.1 module name declared in the "
                "DEFINITIONS header, "
                "(4) set status='done' when all modules from that RFC are extracted. "
                "Area names are folder names under schemas/ as described at "
                "https://www.rfc-editor.org/retrieve/ — use 'uncategorized' when unsure."
            ),
        },
        "rfcs": results,
    }

    out = Path(args.output)
    out.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    print(f"\nFound {len(results)} RFCs with ASN.1 module definitions.", file=sys.stderr)
    print(f"Manifest written to: {out}\n", file=sys.stderr)
    print("By technology area:", file=sys.stderr)
    for area, count in sorted(area_counts.items(), key=lambda x: -x[1]):
        bar = "#" * min(count, 60)
        print(f"  {area:15s} {count:4d}  {bar}", file=sys.stderr)


if __name__ == "__main__":
    main()
