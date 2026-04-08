# Batch task: implement missing modules in `synta-krb5`

**9 modules** to implement, in dependency order.
**9 ready** (no blocked imports) · **0 blocked** (need dependencies first).

Work through this list top-to-bottom. Each module's detailed task file
is in `gap-report/tasks/<ModuleName>.md`.

---

## Ready to implement (no blocked imports)

| Priority | Module | RFC | Task file |
|----------|--------|-----|-----------|
|  90 | `KerberosV5CAMMAC` | 7751 | [`KerberosV5CAMMAC.md`](KerberosV5CAMMAC.md) |
|  90 | `KerberosV5AuthenticationIndicators` | 8129 | [`KerberosV5AuthenticationIndicators.md`](KerberosV5AuthenticationIndicators.md) |
|  90 | `KerberosV5-PK-INIT-Agility-SPEC` | 8636 | [`KerberosV5-PK-INIT-Agility-SPEC.md`](KerberosV5-PK-INIT-Agility-SPEC.md) |
|  80 | `GSS-API` | 4121 | [`GSS-API.md`](GSS-API.md) |
|  80 | `OTPKerberos` | 6560 | [`OTPKerberos.md`](OTPKerberos.md) |
|  70 | `GSSAPI` | 1507 | [`GSSAPI.md`](GSSAPI.md) |
|  65 | `KerberosV5SPAKE` | 9588 | [`KerberosV5SPAKE.md`](KerberosV5SPAKE.md) |
|  55 | `GSS-API` | 2743 | [`GSS-API.md`](GSS-API.md) |
|  55 | `GSS-API` | 7055 | [`GSS-API.md`](GSS-API.md) |

---

## Blocked (implement dependencies first)

*(none)*

---

## Implementation notes

- All modules in this batch target the `synta-krb5` crate.
- See individual task files for per-module steps.
- Run `cargo test -p synta-krb5` after each module.
- Update `gap-report/missing.json` status after each successful implementation.