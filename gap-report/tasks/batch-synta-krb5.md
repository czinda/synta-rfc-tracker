# Batch task: implement missing modules in `synta-krb5`

**1 modules** to implement, in dependency order.
**1 ready** (no blocked imports) · **0 blocked** (need dependencies first).

Work through this list top-to-bottom. Each module's detailed task file
is in `gap-report/tasks/<ModuleName>.md`.

---

## Ready to implement (no blocked imports)

| Priority | Module | RFC | Task file |
|----------|--------|-----|-----------|
|  90 | `KerberosV5-PK-INIT-Agility-SPEC` | 8636 | [`KerberosV5-PK-INIT-Agility-SPEC.md`](KerberosV5-PK-INIT-Agility-SPEC.md) |

---

## Blocked (implement dependencies first)

*(none)*

---

## Implementation notes

- All modules in this batch target the `synta-krb5` crate.
- See individual task files for per-module steps.
- Run `cargo test -p synta-krb5` after each module.
- Update `gap-report/missing.json` status after each successful implementation.