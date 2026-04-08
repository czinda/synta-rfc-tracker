#!/usr/bin/env python3
"""
review-modules.py — Interactive review of undecided ASN.1 modules.

Reads:
  gap-report/report.json          Current analysis results
  scripts/rejections.json         Existing rejection decisions
  scripts/approvals.json          Existing implementation approvals

Writes:
  scripts/rejections.json         Updated with rejection decisions (written after each choice)
  scripts/approvals.json          Updated with approval decisions (written after each choice)

Usage:
  python3 scripts/review-modules.py [OPTIONS]

Options:
  --report <path>     Gap report file (default: gap-report/report.json)
  --rejections <path> Rejections file (default: scripts/rejections.json)
  --approvals <path>  Approvals file  (default: scripts/approvals.json)
  --area <name>       Filter by technology area
  --status <s>        Filter by status: missing, partial, all (default: all)
  --show-rejected     Start in rejected-modules view (review existing decisions)
"""

import argparse
import json
import os
import sys
import textwrap
from datetime import date
from pathlib import Path


# ── Terminal helpers ──────────────────────────────────────────────────────────

def _clear():
    os.system("clear" if os.name == "posix" else "cls")


def _width() -> int:
    try:
        return min(os.get_terminal_size().columns, 120)
    except OSError:
        return 80


def _rule(char="═", label=""):
    w = _width()
    if label:
        pad = (w - len(label) - 2) // 2
        return char * pad + " " + label + " " + char * (w - pad - len(label) - 2)
    return char * w


def _wrap(text: str, indent: int = 2) -> str:
    prefix = " " * indent
    return textwrap.fill(text, width=_width() - indent,
                         initial_indent=prefix, subsequent_indent=prefix)


def _color(text: str, code: str) -> str:
    """Apply ANSI color if stdout is a tty."""
    if not sys.stdout.isatty():
        return text
    return f"\033[{code}m{text}\033[0m"


def _green(t):  return _color(t, "32")
def _yellow(t): return _color(t, "33")
def _red(t):    return _color(t, "31")
def _cyan(t):   return _color(t, "36")
def _bold(t):   return _color(t, "1")
def _dim(t):    return _color(t, "2")


# ── Data loading ──────────────────────────────────────────────────────────────

def load_report(report_path: Path) -> dict:
    if not report_path.exists():
        sys.exit(f"ERROR: report not found: {report_path}\n"
                 "Run analyze-synta-gap.sh first.")
    return json.loads(report_path.read_text())


def load_rejections(rejections_path: Path) -> dict:
    if not rejections_path.exists():
        return {"version": 1, "description": _REJECTIONS_DESC, "rejections": {}}
    data = json.loads(rejections_path.read_text())
    data.setdefault("rejections", {})
    return data


def save_rejections(rejections_path: Path, data: dict) -> None:
    rejections_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                               encoding="utf-8")


def load_approvals(approvals_path: Path) -> dict:
    if not approvals_path.exists():
        return {"version": 1, "description": _APPROVALS_DESC, "approvals": {}}
    data = json.loads(approvals_path.read_text())
    data.setdefault("approvals", {})
    return data


def save_approvals(approvals_path: Path, data: dict) -> None:
    approvals_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                              encoding="utf-8")


_REJECTIONS_DESC = (
    "Per-module rejection decisions. Modules listed here are excluded from "
    "missing/partial reports. Add entries whenever a module is deliberately "
    "not-implemented. Valid statuses: 'deferred' (revisit later), "
    "'out-of-scope' (never), 'scanner-artefact' (not a real module)."
)

_APPROVALS_DESC = (
    "Per-module implementation approval decisions. Modules listed here have "
    "been explicitly approved for implementation in synta. They remain in "
    "missing/partial reports but are flagged as approved targets."
)

# ── Module display ────────────────────────────────────────────────────────────

_STATUS_LABELS = {
    "approved":         _green("approved"),
    "deferred":         _yellow("deferred"),
    "out-of-scope":     _red("out-of-scope"),
    "scanner-artefact": _dim("scanner-artefact"),
}

_STATUS_NAMES = {
    "i": "approved",
    "d": "deferred",
    "o": "out-of-scope",
    "a": "scanner-artefact",
}

_DEFAULT_REASONS = {
    "approved":         "Approved for implementation in synta.",
    "deferred":         "Valid module; not a current implementation priority.",
    "out-of-scope":     "Outside synta's intended scope; will not implement.",
    "scanner-artefact": "Not a real ASN.1 module; name extracted from RFC prose by scanner.",
}


def _fmt_imports(imports: dict) -> list[str]:
    lines = []
    covered = imports.get("covered", [])
    missing = imports.get("missing", [])
    if not covered and not missing:
        lines.append(_dim("  (no imports — self-contained module)"))
        return lines
    for m in covered:
        lines.append(_green(f"  ✓ {m}"))
    for m in missing:
        lines.append(_red(f"  ✗ {m}  ← MISSING (implement this first)"))
    return lines


def show_module(mod: dict, index: int, total: int,
                rejection: dict | None, approval: dict | None,
                session_count: int) -> None:
    _clear()
    w = _width()

    # Header
    progress = f"[{index + 1}/{total}]  session decisions: {session_count}"
    status_str = _yellow("partial") if mod["status"] == "partial" else _cyan("missing")
    pri_str = str(mod["priority"])
    header = (f"{_bold(mod['module'])}   "
              f"RFC {mod['rfc'] or '?'} · {mod['area']} · {status_str} · priority {pri_str}")
    print(_rule(label=progress))
    print()
    print(" " + header)
    print()

    # Current decision (rejection or approval)
    if approval:
        print(_bold("  Current decision:"), _STATUS_LABELS["approved"])
        if approval.get("reason"):
            print(_wrap(approval["reason"], 4))
        if approval.get("decided"):
            print(_dim(f"    Decided: {approval['decided']}"))
        print()
    elif rejection:
        print(_bold("  Current decision:"),
              _STATUS_LABELS.get(rejection["status"], rejection["status"]))
        if rejection.get("rejection_reason"):
            print(_wrap(rejection["rejection_reason"], 4))
        if rejection.get("rejection_decided"):
            print(_dim(f"    Decided: {rejection['rejection_decided']}"))
        print()

    # Imports
    print(_bold("  Imports:"))
    for line in _fmt_imports(mod.get("imports", {})):
        print(line)
    print()

    # Suggested crate
    crate = mod.get("suggested_synta_crate", "—")
    print(f"  {_bold('Suggested crate:')} {crate}")

    # Notes
    notes = mod.get("notes", "").strip()
    if notes:
        print()
        print(_bold("  Notes:"))
        print(_wrap(notes))

    print()
    print(_rule("─"))


def show_list(modules: list[dict], rejections_data: dict, approvals_data: dict,
              page: int, page_size: int,
              area_filter: str | None, status_filter: str,
              session_count: int) -> int:
    """
    Render the paginated module list.
    Returns total number of filtered modules.
    """
    rej = rejections_data["rejections"]
    app = approvals_data["approvals"]
    filtered = [m for m in modules if _passes_filter(m, rej, app, area_filter, status_filter)]
    total = len(filtered)

    _clear()
    print(_rule(label="Module Review"))
    counts_str = (f"  {_bold(str(total))} modules to review"
                  f"  |  {_green(str(session_count))} decided this session")
    filter_str = f"  Area: {area_filter or 'all'}  |  Status: {status_filter}"
    print(counts_str)
    print(_dim(filter_str))
    print()

    start = page * page_size
    end   = min(start + page_size, total)
    page_items = filtered[start:end]

    # Column widths
    num_w   = len(str(total)) + 1
    pri_w   = 4
    mod_w   = max((len(m["module"]) for m in page_items), default=20)
    mod_w   = max(mod_w, 20)
    rfc_w   = 5
    area_w  = 13

    header = (f"  {'#':>{num_w}}  {'Pri':>{pri_w}}  "
              f"{'Module':<{mod_w}}  {'RFC':>{rfc_w}}  "
              f"{'Area':<{area_w}}  Status")
    print(_bold(header))
    print("  " + "─" * (_width() - 4))

    for i, mod in enumerate(page_items, start=start + 1):
        in_rej = mod["module"] in rej
        in_app = mod["module"] in app
        status = mod["status"]
        rfc_str = str(mod["rfc"]) if mod["rfc"] else "—"

        if in_app:
            status_label = _green("[approved]")
            num_label = f"{i:>{num_w}}"
        elif in_rej:
            rej_status = rej[mod["module"]].get("status", "?")
            status_label = _dim(f"[{rej_status}]")
            num_label = _dim(f"{i:>{num_w}}")
        elif status == "partial":
            status_label = _yellow("partial")
            num_label = f"{i:>{num_w}}"
        else:
            status_label = _cyan("missing")
            num_label = f"{i:>{num_w}}"

        line = (f"  {num_label}  {mod['priority']:>{pri_w}}  "
                f"{mod['module']:<{mod_w}}  {rfc_str:>{rfc_w}}  "
                f"{mod['area']:<{area_w}}  {status_label}")
        print(line)

    print()
    pages_total = max(1, (total + page_size - 1) // page_size)
    if pages_total > 1:
        print(_dim(f"  Page {page + 1}/{pages_total}  "
                   f"(showing {start + 1}–{end} of {total})"))
        print()

    return total


def _passes_filter(mod: dict, rej: dict, app: dict,
                   area_filter: str | None, status_filter: str) -> bool:
    if area_filter and mod["area"] != area_filter:
        return False
    in_rej = mod["module"] in rej
    in_app = mod["module"] in app
    decided = in_rej or in_app
    if status_filter == "undecided" and decided:
        return False
    if status_filter == "rejected" and not in_rej:
        return False
    if status_filter == "approved" and not in_app:
        return False
    if status_filter in ("missing", "partial") and mod["status"] != status_filter:
        return False
    return True


# ── Decision prompts ──────────────────────────────────────────────────────────

def prompt_reason(status: str, current_reason: str = "") -> str | None:
    """
    Prompt the user for a rejection reason.
    Returns the reason string, or None to cancel.
    """
    default = current_reason or _DEFAULT_REASONS.get(status, "")
    print()
    print(f"  Reason ({_dim('Enter for default, Ctrl+C to cancel')})")
    if default:
        print(_dim(f"  Default: {default}"))
    print()
    try:
        raw = input("  > ").strip()
    except (KeyboardInterrupt, EOFError):
        return None
    return raw if raw else default


def make_decision(mod: dict,
                  rejections_data: dict, rejections_path: Path,
                  approvals_data: dict, approvals_path: Path,
                  index: int, total: int,
                  session_count: int) -> tuple[bool, int]:
    """
    Interactive per-module decision loop.
    Returns (should_continue_to_next, updated_session_count).
    """
    rej = rejections_data["rejections"]
    app = approvals_data["approvals"]
    current_rejection = rej.get(mod["module"])
    current_approval  = app.get(mod["module"])

    while True:
        show_module(mod, index, total, current_rejection, current_approval, session_count)

        options = [
            ("s", "Skip — keep undecided, review later"),
            ("i", _green("Implement") + " — approve for implementation in synta"),
            ("d", "Defer — valid module, not a current priority"),
            ("o", "Out of scope — will not implement"),
            ("a", "Artefact — not a real ASN.1 module (scanner error)"),
        ]
        if current_rejection or current_approval:
            options.append(("l", "Lift — remove this decision"))
        options += [
            ("p", "Previous module"),
            ("q", "Quit and return to list"),
        ]

        print(_bold("  Decision:"))
        for key, label in options:
            print(f"    [{_bold(key)}] {label}")
        print()

        try:
            choice = input("  Choice: ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            return False, session_count

        if choice == "s":
            return True, session_count

        if choice in _STATUS_NAMES:
            status = _STATUS_NAMES[choice]
            current_reason = (
                current_approval.get("reason", "") if current_approval
                else current_rejection.get("rejection_reason", "") if current_rejection
                else ""
            )
            reason = prompt_reason(status, current_reason)
            if reason is None:
                continue  # cancelled — redisplay

            if status == "approved":
                # Remove from rejections if present, add to approvals
                rej.pop(mod["module"], None)
                app[mod["module"]] = {
                    "reason":  reason,
                    "rfc":     mod["rfc"],
                    "decided": date.today().isoformat(),
                }
                save_rejections(rejections_path, rejections_data)
                save_approvals(approvals_path, approvals_data)
                current_approval  = app[mod["module"]]
                current_rejection = None
                print()
                print(_green(f"  ✓ Approved: {mod['module']}"))
            else:
                # Remove from approvals if present, add to rejections
                app.pop(mod["module"], None)
                rej[mod["module"]] = {
                    "status":  status,
                    "reason":  reason,
                    "rfc":     mod["rfc"],
                    "decided": date.today().isoformat(),
                }
                save_approvals(approvals_path, approvals_data)
                save_rejections(rejections_path, rejections_data)
                current_rejection = rej[mod["module"]]
                current_approval  = None
                print()
                print(_yellow(f"  ✓ Recorded: {mod['module']} → {status}"))

            print()
            session_count += 1
            try:
                input("  [Enter] to continue…")
            except (KeyboardInterrupt, EOFError):
                return False, session_count
            return True, session_count

        if choice == "l" and (current_rejection or current_approval):
            rej.pop(mod["module"], None)
            app.pop(mod["module"], None)
            save_rejections(rejections_path, rejections_data)
            save_approvals(approvals_path, approvals_data)
            current_rejection = None
            current_approval  = None
            session_count += 1
            print()
            print(_yellow(f"  ↩ Decision lifted for {mod['module']}"))
            print()
            try:
                input("  [Enter] to continue…")
            except (KeyboardInterrupt, EOFError):
                return False, session_count
            return True, session_count

        if choice == "p":
            return False, session_count

        if choice == "q":
            return None, session_count  # None = quit to list

        print(_red("  Unknown choice — try again."))


# ── Area filter selection ─────────────────────────────────────────────────────

def select_area(modules: list[dict]) -> str | None:
    from collections import Counter
    areas = Counter(m["area"] for m in modules)
    print()
    print(_bold("  Available areas:"))
    print(f"    [0] all")
    for i, (area, count) in enumerate(sorted(areas.items()), 1):
        print(f"    [{i}] {area}  ({count} modules)")
    print()
    try:
        choice = input("  Select area number [0=all]: ").strip()
    except (KeyboardInterrupt, EOFError):
        return None  # keep current
    if not choice or choice == "0":
        return None
    items = sorted(areas.items())
    try:
        idx = int(choice) - 1
        if 0 <= idx < len(items):
            return items[idx][0]
    except ValueError:
        pass
    print(_red("  Invalid selection."))
    return None


# ── Rejected-modules review ───────────────────────────────────────────────────

def review_decided(modules: list[dict],
                   rejections_data: dict, rejections_path: Path,
                   approvals_data: dict, approvals_path: Path) -> int:
    """Browse and optionally lift existing rejection/approval decisions. Returns session count."""
    rej = rejections_data["rejections"]
    app = approvals_data["approvals"]
    decided_names = set(rej.keys()) | set(app.keys())
    decided_mods = [m for m in modules if m["module"] in decided_names]

    if not decided_mods:
        print()
        print(_dim("  No decisions recorded yet."))
        print()
        input("  [Enter] to return…")
        return 0

    session_count = 0
    idx = 0
    while idx < len(decided_mods):
        mod = decided_mods[idx]
        go_next, session_count = make_decision(
            mod, rejections_data, rejections_path,
            approvals_data, approvals_path,
            idx, len(decided_mods), session_count,
        )
        if go_next is None:
            break
        if go_next:
            idx += 1
        else:
            idx = max(0, idx - 1)

    return session_count


# ── Main review loop ──────────────────────────────────────────────────────────

def run_review(modules: list[dict],
               rejections_data: dict, rejections_path: Path,
               approvals_data: dict, approvals_path: Path,
               initial_area: str | None, initial_status: str,
               start_in_rejected: bool) -> None:
    """Main interactive loop."""

    if start_in_rejected:
        review_decided(modules, rejections_data, rejections_path,
                       approvals_data, approvals_path)

    area_filter   = initial_area
    status_filter = initial_status
    page          = 0
    page_size     = 20
    session_count = 0

    rej = rejections_data["rejections"]
    app = approvals_data["approvals"]

    while True:
        total = show_list(modules, rejections_data, approvals_data,
                          page, page_size, area_filter, status_filter,
                          session_count)
        pages_total = max(1, (total + page_size - 1) // page_size)

        prompt_parts = [
            "number to review",
            _bold("n") + "ext page",
            _bold("p") + "rev page",
        ]
        if area_filter:
            prompt_parts.append(_bold("A") + "ll areas")
        else:
            prompt_parts.append(_bold("f") + "ilter area")
        prompt_parts += [
            _bold("u") + "ndecided only" if status_filter != "undecided" else _bold("U") + "ll list",
            _bold("r") + "eview decisions",
            _bold("q") + "uit",
        ]
        print("  " + " · ".join(prompt_parts))
        print()

        try:
            raw = input("  > ").strip()
        except (KeyboardInterrupt, EOFError):
            break

        if not raw:
            continue

        cmd = raw.lower()

        if cmd == "q":
            break

        if cmd in ("n", "next"):
            page = min(page + 1, pages_total - 1)
            continue

        if cmd in ("p", "prev"):
            page = max(page - 1, 0)
            continue

        if cmd == "f":
            new_area = select_area(modules)
            if new_area is not None:
                area_filter = new_area
                page = 0
            continue

        if cmd == "a":
            area_filter = None
            page = 0
            continue

        if cmd == "u":
            status_filter = "undecided" if status_filter != "undecided" else "all"
            page = 0
            continue

        if cmd == "r":
            n = review_decided(modules, rejections_data, rejections_path,
                               approvals_data, approvals_path)
            session_count += n
            continue

        # Numeric selection
        try:
            num = int(raw)
        except ValueError:
            print(_red("  Unknown command."))
            continue

        filtered = [m for m in modules if _passes_filter(m, rej, app, area_filter, status_filter)]
        if num < 1 or num > len(filtered):
            print(_red(f"  Number out of range (1–{len(filtered)})."))
            continue

        # Drill into the module at that absolute position, then walk forward
        idx = num - 1
        while idx < len(filtered):
            mod = filtered[idx]
            go_next, session_count = make_decision(
                mod, rejections_data, rejections_path,
                approvals_data, approvals_path,
                idx, len(filtered), session_count,
            )
            if go_next is None:  # quit → back to list
                break
            if go_next:
                idx += 1
            else:
                idx = max(0, idx - 1)

        # Recalculate page to keep the user near where they were
        page = (num - 1) // page_size

    _clear()
    print(_rule())
    print()
    print(f"  Review complete.  {_green(str(session_count))} decision(s) recorded this session.")
    print(f"  Rejections: {rejections_path}")
    print(f"  Approvals:  {approvals_path}")
    print()
    print(_dim("  Re-run analyze-synta-gap.sh to apply decisions to the gap report."))
    print()
    print(_rule())
    print()


# ── Entry point ───────────────────────────────────────────────────────────────

def main() -> None:
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    ap.add_argument("--report",     default="gap-report/report.json",
                    help="Gap report file (default: gap-report/report.json)")
    ap.add_argument("--rejections", default="scripts/rejections.json",
                    help="Rejections file (default: scripts/rejections.json)")
    ap.add_argument("--approvals",  default="scripts/approvals.json",
                    help="Approvals file  (default: scripts/approvals.json)")
    ap.add_argument("--area",       default=None,
                    help="Pre-filter by technology area")
    ap.add_argument("--status",     default="all",
                    choices=["all", "missing", "partial", "undecided", "rejected"],
                    help="Pre-filter by module status (default: all)")
    ap.add_argument("--show-rejected", action="store_true",
                    help="Open directly in rejected-modules view")
    args = ap.parse_args()

    repo_root       = Path.cwd()
    report_path     = (repo_root / args.report).resolve()
    rejections_path = (repo_root / args.rejections).resolve()
    approvals_path  = (repo_root / args.approvals).resolve()

    report          = load_report(report_path)
    rejections_data = load_rejections(rejections_path)
    approvals_data  = load_approvals(approvals_path)

    # Combine missing + partial, sorted by priority descending
    modules = sorted(
        report.get("missing", []) + report.get("partial", []),
        key=lambda m: (-m["priority"], m["module"]),
    )

    if not modules:
        print("No missing or partial modules found. Nothing to review.")
        sys.exit(0)

    meta = report.get("meta", {})
    counts = meta.get("counts", {})
    print(_rule(label="Synta Module Review"))
    print()
    print(f"  Report:   {report_path}")
    print(f"  Synta:    {meta.get('synta_branch', '?')} @ {meta.get('synta_commit', '?')[:12]}")
    print(f"  Modules:  {counts.get('missing', 0)} missing · "
          f"{counts.get('partial', 0)} partial · "
          f"{len(rejections_data['rejections'])} rejected · "
          f"{len(approvals_data['approvals'])} approved")
    print()

    run_review(modules, rejections_data, rejections_path,
               approvals_data, approvals_path,
               initial_area=args.area,
               initial_status=args.status,
               start_in_rejected=args.show_rejected)


if __name__ == "__main__":
    main()
