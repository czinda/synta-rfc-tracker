You are conducting an interactive review of undecided ASN.1 modules from the synta gap report. Walk the user through each module one at a time, record their decisions into `scripts/rejections.json` (for rejections) and `scripts/approvals.json` (for implementation approvals), and re-run the gap analysis when they are done.

## Arguments

`$ARGUMENTS` may contain zero or more of:
- An area name: `security`, `applications`, `internet`, `routing`, `realtime`, `transport`, `ops`, `uncategorized`
- A status filter: `missing`, `partial`, `undecided` (default — excludes already-decided), `all`
- The word `rejected` — review existing rejection/approval decisions instead of undecided modules

Parse these from `$ARGUMENTS` before doing anything else.

## Step 1 — Load data

Read all three files:
- `gap-report/report.json` — current analysis (modules lists under keys `missing` and `partial`)
- `scripts/rejections.json` — existing rejection decisions (under key `rejections`)
- `scripts/approvals.json` — existing implementation approvals (under key `approvals`)

If `gap-report/report.json` does not exist, tell the user to run the analysis first:
```
./scripts/analyze-synta-gap.sh --skip-mirror --skip-scan --skip-clone
```
Then stop.

## Step 2 — Build the module list

Combine `report["missing"]` and `report["partial"]` into one list, sorted by `priority` descending (then `module` ascending as a tiebreaker).

Apply filters from `$ARGUMENTS`:
- Area filter: keep only modules whose `area` matches.
- `undecided` (default): exclude modules that are keys in either `rejections` or `approvals`.
- `missing` / `partial`: keep only modules with that `status`.
- `all`: no filtering beyond area.
- `rejected`: work from decided modules only (lift or edit existing decisions).

## Step 3 — Show an opening summary

Print a concise table: total modules to review, how many already rejected, the active filters. Then show the first 15 modules as a numbered list:

```
Priority  Module                              RFC   Area        Status
──────────────────────────────────────────────────────────────────────
  90  ACE-88                              7773  security    missing
  90  CborContentTypes                    8769  security    missing
  ...
```

Tell the user:
> Type a number to jump to that module, **next** to start from #1, or **quit** to exit.
> You can also say **filter <area>** or **undecided** at any time to narrow the list.

## Step 4 — Per-module review loop

When the user selects a module (by number, or via **next**), display its full detail block:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[3 / 268]  CMSECCAlgs-2009-02          RFC 5753
           area: security · status: partial · priority: 45
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Imports
  ✓ covered:  (none)
  ✗ missing:  PKIXAlgs-2009, PKIX1-PSS-OAEP-Algorithms-2009, AlgorithmInformation-2009

Notes: Some types already implemented in synta source; blocked on 3 missing imports

Suggested crate: synta-certificate
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Decision: [s]kip · [i]mplement · [d]efer · [o]ut-of-scope · [a]rtefact · [l]ift · [q]uit
```

If the module already has a decision (rejection or approval), show it:
```
Current decision: approved (2026-04-06)
Reason: Approved for implementation in synta-certificate.
```
and offer `[l]ift` to remove it.

### Accepting the user's decision

Accept any of these inputs (case-insensitive, prefix match is fine):
- `s` / `skip` — move to the next module, no change
- `i` / `implement` / `approve` — approve for implementation; write to `scripts/approvals.json`
- `d` / `defer` — record status `"deferred"` in `scripts/rejections.json`
- `o` / `out` / `out-of-scope` — record status `"out-of-scope"` in `scripts/rejections.json`
- `a` / `artefact` / `artifact` — record status `"scanner-artefact"` in `scripts/rejections.json`
- `l` / `lift` — remove the existing decision from whichever file holds it
- `q` / `quit` / `done` — finish the review loop
- A bare number — jump to that module by list position

When the decision requires a reason (`i`, `d`, `o`, `a`):
1. Suggest a default reason based on the module's content and notes.
2. Ask: *"Reason (Enter to accept default):"*
3. If the user provides text, use it; if they just press Enter, use the default.

### Writing the decision

After each decision, **immediately** update the appropriate file:

For `i` / implement — add or replace in `scripts/approvals.json` under key `"approvals"`:
```json
"ModuleName": {
  "reason": "<reason text>",
  "rfc": <rfc number or null>,
  "decided": "<today's date YYYY-MM-DD>"
}
```
Also remove the module from `scripts/rejections.json` if it was previously rejected.

For `d`/`o`/`a` — add or replace in `scripts/rejections.json` under key `"rejections"`:
```json
"ModuleName": {
  "status": "deferred",
  "reason": "<reason text>",
  "rfc": <rfc number or null>,
  "decided": "<today's date YYYY-MM-DD>"
}
```
Also remove the module from `scripts/approvals.json` if it was previously approved.

For `l` — remove the key from whichever file (or both) holds it.

Write the full file back (preserve formatting: 2-space indent, trailing newline).

Confirm each write with a brief inline message:
> ✓ **CERT-IMAGE-MODULE** → approved
> ✓ **CMSECCAlgs-2009-02** → deferred

Then immediately show the next undecided module without waiting.

### Navigation during review

At any point the user may type:
- **list** — reprint the current filtered list
- **filter \<area\>** — switch area filter and restart from #1
- **undecided** — toggle to undecided-only view
- **all** — remove all filters
- **rejected** — switch to reviewing existing rejections

## Step 5 — Finish

When the user types **quit**/**done**, or when all modules in the filtered list have been reviewed:

1. Print a summary: how many decisions were made this session, breakdown by status.
2. Ask: *"Re-run the gap analysis to apply these decisions? [Y/n]"*
3. If yes (default), run:
   ```bash
   ./scripts/analyze-synta-gap.sh --skip-mirror --skip-scan --skip-clone
   ```
   and show the updated counts from the output.
4. Print the path to `gap-report/summary.md` so the user can review the full report.

## Important rules

- **Write after every decision** — never batch writes. If the user quits mid-session, earlier decisions must already be saved.
- **Never invent decisions** — only record what the user explicitly chose.
- **Preserve untouched entries** — when writing back either file, keep all entries not modified this session.
- **Approvals and rejections are mutually exclusive** — approving a previously-rejected module removes it from rejections.json, and vice versa.
- **Skip already-decided modules** by default (status filter `undecided`), but allow the user to visit them via `[l]ift` or the `rejected` view.
- **Be concise** — keep module detail blocks compact. Do not add commentary beyond what is shown in the template above.
