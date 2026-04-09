# RFC ASN.1 Schema Repository

A mirror of the RFC Editor text archive and an automated pipeline that extracts
ASN.1 module definitions from it, tracks which ones are implemented in the
[synta](https://codeberg.org/abbra/synta) Rust ASN.1 library, and produces
prioritised work queues for implementation agents.

---

## Repository layout

```
origin/                   Full RFC text mirror (rsync from rfc-editor.org)
schemas/                  Extracted ASN.1 modules, one file per module
  security/               …grouped by technology area
  applications/
  internet/
  routing/
  ops/
  realtime/
  transport/
  uncategorized/
gap-report/               Latest gap analysis output
  covered.json            Modules implemented in synta
  missing.json            Missing modules, priority-ranked
  approved.json           Modules approved for implementation
  rejected.json           Modules suppressed by rejection decisions
  partial-coverage-instructions.md  Guidance for partial-coverage modules
  summary.md              Human-readable gap report
  diff.json               Delta from the previous run
  states/                 Historical snapshots (one JSON per run)
  tasks/                  Agent-ready implementation instructions
    README.md             Entry point — task index by crate and priority
    <ModuleName>.md       Self-contained brief per missing module
    batch-<crate>.md      Dependency-ordered task list per synta crate
scripts/
  mirror-rfcs.sh          Sync RFC mirror from rfc-editor.org
  identify-asn1-rfcs.py   Scan mirror → asn1-manifest.json
  gap_analysis.py         Cross-reference manifest against synta
  analyze-synta-gap.sh    Full pipeline orchestrator
  review-modules.py       Interactive module approval/rejection helper
  module-aliases.json     RFC module name → synta module name mapping
  rejections.json         Per-module rejection decisions (hand-maintained)
  approvals.json          Per-module implementation approvals (hand-maintained)
asn1-manifest.json        RFC module inventory (687 RFCs, 882 ASN.1 modules)
CLAUDE.md                 Agent handbook (read this before invoking any agent)
```

---

## Quick start

### 1. Initial mirror sync

```bash
./scripts/mirror-rfcs.sh
```

Downloads ~830 MB of RFC text files into `origin/` using rsync from
`rsync.rfc-editor.org::rfcs-text-only`. Subsequent runs are incremental.

### 2. Scan for ASN.1 modules

```bash
python3 scripts/identify-asn1-rfcs.py
```

Scans all RFC text files and writes `asn1-manifest.json` — a list of every RFC
that contains at least one ASN.1 module definition, with the module names and
a technology area classification.

### 3. Run the gap analysis

```bash
./scripts/analyze-synta-gap.sh
```

Clones/updates synta, optionally refreshes the mirror and manifest, then
produces `gap-report/` with a prioritised list of missing modules.

For faster iteration when RFC data is already current:

```bash
./scripts/analyze-synta-gap.sh --skip-mirror --skip-scan
```

To analyse a specific synta branch or fork:

```bash
./scripts/analyze-synta-gap.sh --branch feature/ldap-module
./scripts/analyze-synta-gap.sh --synta-url https://codeberg.org/yourfork/synta --branch dev
```

---

## Pipeline in detail

```
rfc-editor.org
      │  rsync
      ▼
  origin/*.txt          (9 970 RFC text files, ~830 MB)
      │  identify-asn1-rfcs.py
      ▼
asn1-manifest.json      (687 RFCs · 882 ASN.1 modules · area-classified)
      │  asn1-extractor agent
      ▼
  schemas/<area>/       (one .asn1 file per module, verbatim from RFC)
      │
      │   synta/asn1/   (26 schemas currently in synta)
      │  gap_analysis.py
      ▼
gap-report/             (covered · missing · diff · state snapshot)
      │  synta-implementer agent
      ▼
  synta PR
```

Each stage can run independently; later stages reuse the outputs of earlier ones.

---

## Gap report

The current report (run against synta `feature/combined`) classifies 882 ASN.1 modules
found across 687 RFCs:

| Status | Modules | Description |
|--------|--------:|-------------|
| Covered in synta | 62 | Module name matched in synta's `asn1/` schemas |
| Approved (pending impl) | 3 | Approved for implementation; task files ready |
| Missing | 223 | Not in synta; ranked by implementation priority |
| Partial | 4 | Some types present in synta source but no full schema |
| Superseded | 69 | Older RFC obsoleted by a newer one |
| Out-of-scope (MIBs) | 514 | SNMP Management Information Base schemas |
| Rejected | 10 | Explicitly excluded (scanner artefacts, out-of-scope) |

**137 missing modules are immediately implementable** — all their IMPORT
dependencies are already satisfied by synta's existing types.

Top candidates (security area, priority 90, no blocked imports):

| Module | RFC | Suggested crate |
|--------|-----|-----------------|
| `KeyPackageReceiptAndErrorModuleV2` | 7191 | synta-certificate |
| `CertBundle` | 7296 | synta-certificate |
| `PKIXNaiRealm08` | 7585 | synta-certificate |
| `ACE-08` | 7773 | synta-certificate |
| `Mod-EST-Alt-Challenge` | 7894 | synta-certificate |
| `TN-Module-2016` | 8226 | synta-certificate |
| `KerberosV5-PK-INIT-Agility-SPEC` | 8636 | synta-krb5 |
| `HashedRootKeyCertExtn` | 8649 | synta-certificate |
| `PKIXAlgsForSHAKE-2019` | 8692 | synta-certificate |
| `ANIMA-ACP-2020` | 8994 | synta-certificate |

See `gap-report/missing.json` for the full ranked list with IMPORTS details and
per-module notes, and `gap-report/tasks/README.md` for the agent-ready
implementation briefs.

---

## Agents

Five agents are defined in `CLAUDE.md` with full step-by-step instructions.
They are designed to be invoked by Claude Code or another LLM agent:

| Agent | Role |
|-------|------|
| **rfc-mirror** | Sync `origin/` from rfc-editor.org |
| **asn1-scanner** | Refresh `asn1-manifest.json` |
| **asn1-extractor** | Extract ASN.1 module text into `schemas/` |
| **synta-gap-analyzer** | Produce `gap-report/` from manifest vs synta |
| **synta-implementer** | Implement missing modules in the synta workspace |

A Claude Code slash command is also available for interactive human review:

| Command | Role |
|---------|------|
| `/review-modules [area] [filter]` | Walk through missing/partial modules one by one; record `approve`, `defer`, `out-of-scope`, or `artefact` decisions into `approvals.json` / `rejections.json` |

The `analyze-synta-gap.sh` script automates the rfc-mirror → asn1-scanner →
synta-gap-analyzer chain without requiring an agent.

---

## Requirements

- `rsync` — RFC mirror sync
- Python 3.11+ — scanning and gap analysis (no third-party packages needed)
- `git` — synta checkout management

The gap analysis writes no Rust code; it only reads the synta workspace.
The synta-implementer agent requires a working Rust toolchain in the synta repo.
