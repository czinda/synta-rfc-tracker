# Partial Coverage Improvement Instructions

**Generated:** 2026-04-07  
**Synta:** `main` @ `1bf6e87b2f20`  
**Actionable partial modules:** 6  
**Rejected this session:** GOST (3 modules), COPS-PR-SPPI

Changes since previous revision:
- `OCSP-2013-88` promoted to **covered** via alias
- 5 modules rejected (LDAPv2, IS-IS artefact, X.400, SNMP PIB, legacy MIB)
- GOST modules (RFC 4490) and `COPS-PR-SPPI` (RFC 3159) rejected as out-of-scope
- `COPS-PR-SPPI` newly appeared as partial on synta `1bf6e87b` — immediately rejected

---

## Summary table

| Priority | Module | RFC | Action | Blocker |
|----------|--------|-----|--------|---------|
| 80 | `ExtendedSecurityServices` | 2634 | **implement** | none — all imports satisfied |
| 80 | `PKIXTSP` | 3161 | **implement** | none — all imports satisfied |
| 65 | `AlgorithmInformation-2009` | 5912 | **implement** | `PKIX1Implicit-2009` (same RFC) |
| 45 | `CMSECCAlgs-2009-02` | 5753 | **implement** | RFC 5912 chain + CMS 2009 modules |
| 45 | `OCSP-2013-08` | 6960 | **implement** | RFC 5912 chain |
| 35 | `PKIXDVCS` | 3029 | **implement** | `ExtendedSecurityServices`, `SecureMimeMessageV3` |

---

## Priority 80 — `ExtendedSecurityServices` (RFC 2634) — **implement now**

### Why it is partial

RFC 2634 ESS adds email-security attributes used by S/MIME: `SigningCertificate`,
`ReceiptRequest`, `ContentHint`, `SecurityLabel`.  CMS vocabulary in synta causes the
partial flag, but none of the ESS-specific types are yet implemented.

### Import status — all satisfied

| Import | Synta coverage |
|--------|---------------|
| `CryptographicMessageSyntax` | `synta-certificate` (via alias → CMS-2009) |
| `PKIX1Implicit88` | `synta-certificate` (via alias → X509-Certificate) |
| `CertificateExtensions` | `synta-certificate` (via alias → X509-Certificate) |

### Steps

1. Extract `ExtendedSecurityServices` from `origin/rfc2634.txt`.
2. Copy to `synta/asn1/ESS.asn1`.
3. Wire in `synta-certificate/build.rs` following the existing schema pattern.
4. Include in `synta-certificate/src/lib.rs`.
5. `cargo build -p synta-certificate && cargo test -p synta-certificate`

**Note:** Implementing ESS unblocks `PKIXDVCS` (priority 35).

---

## Priority 80 — `PKIXTSP` (RFC 3161) — **implement now**

### Why it is partial

RFC 3161 Time-Stamp Protocol.  `PKIStatus`/`PKIStatusInfo` vocabulary shared with CMS
and OCSP triggers the partial flag.  The TSP-specific types — `TSTInfo`,
`TimeStampReq`, `TimeStampResp`, `TimeStampToken` — are absent.

### Import status — all satisfied

| Import | Synta coverage |
|--------|---------------|
| `PKIX1Explicit88` | `synta-certificate` (via alias → X509-Certificate) |
| `PKIX1Implicit88` | `synta-certificate` (via alias → X509-Certificate) |
| `CryptographicMessageSyntax` | `synta-certificate` (via alias → CMS-2009) |
| `PKIXCMP` | `synta-certificate` (via alias → CMP-2023) |

### Steps

1. Extract `PKIXTSP` from `origin/rfc3161.txt`.
2. Copy to `synta/asn1/PKIXTSP.asn1`.
3. Wire in `synta-certificate/build.rs` and include in `src/lib.rs`.
4. `cargo build -p synta-certificate && cargo test -p synta-certificate`

---

## Priority 65 — `AlgorithmInformation-2009` (RFC 5912) — **implement (blocked)**

### Why it is partial

Synta imports `AlgorithmInformation-2009` in `asn1/KEMAlgorithmInformation.asn1`
(RFC 9629), so the name surfaces in synta source.  No standalone schema is registered.

### Blocker — implement RFC 5912 chain in order

All five modules are in `origin/rfc5912.txt`:

| Order | Module | Imports |
|-------|--------|---------|
| 1 | `PKIX1Explicit-2009` | none |
| 2 | `PKIX1Implicit-2009` | PKIX1Explicit-2009 |
| 3 | **`AlgorithmInformation-2009`** | PKIX1Implicit-2009 |
| 4 | `PKIXAlgs-2009` | AlgorithmInformation-2009 |
| 5 | `PKIX-CommonTypes-2009` | AlgorithmInformation-2009 |

Implement all five together in one PR to `synta-certificate`.

### Downstream unblocked

Completing the RFC 5912 chain unblocks both `CMSECCAlgs-2009-02` and `OCSP-2013-08`.

---

## Priority 45 — `CMSECCAlgs-2009-02` (RFC 5753) — **implement (blocked)**

### Why it is partial

RFC 5753 ECC algorithm identifiers for CMS (ECDH, ECMQV).  EC-related OIDs in synta's
PKIXAlgs schema cause the partial flag.

### Blockers

Requires the RFC 5912 chain **plus** CMS 2009-syntax modules from two additional RFCs:

| Missing import | Source RFC |
|----------------|-----------|
| `PKIXAlgs-2009` | RFC 5912 |
| `PKIX1-PSS-OAEP-Algorithms-2009` | RFC 5912 |
| `AlgorithmInformation-2009` | RFC 5912 |
| `CryptographicMessageSyntax-2009` | RFC 5911 |
| `CryptographicMessageSyntaxAlgorithms-2009` | RFC 5911 |
| `CMSAesRsaesOaep-2009` | RFC 5911 |
| `CMS-AES-CCM-and-AES-GCM-2009` | RFC 5084 |

**Order:** RFC 5912 chain → RFC 5911 CMS 2009 modules → RFC 5084 → then this module.

---

## Priority 45 — `OCSP-2013-08` (RFC 6960) — **implement (blocked)**

### Why it is partial

The 2008 information-object syntax variant of OCSP.  Synta covers the 1988-syntax
variant (`OCSP-2013-88` → `OCSP`) via alias.

### Blockers — all from RFC 5912 chain

| Missing import | Source RFC |
|----------------|-----------|
| `PKIX-CommonTypes-2009` | RFC 5912 |
| `AlgorithmInformation-2009` | RFC 5912 |
| `PKIX1Implicit-2009` | RFC 5912 |
| `PKIX1Explicit-2009` | RFC 5912 |
| `PKIXAlgs-2009` | RFC 5912 |

**Implement RFC 5912 chain first**, then this can be done alongside the existing OCSP schema.

---

## Priority 35 — `PKIXDVCS` (RFC 3029) — **implement (blocked)**

### Why it is partial

RFC 3029 Data Validation and Certification Server.  CMS vocabulary causes the partial
flag; none of the DVCS-specific types are implemented.

### Blockers

- `ExtendedSecurityServices` (priority 80, above) — must be done first
- `SecureMimeMessageV3` — S/MIMEv3 module; depends on ESS types

**Implement after ESS is done.**

---

## Recommended implementation sequence

```
Step 1 — Ready now (no blockers)
  ├─ Implement ExtendedSecurityServices (RFC 2634)   [synta-certificate]
  └─ Implement PKIXTSP (RFC 3161)                    [synta-certificate]

Step 2 — RFC 5912 chain (one PR, unblocks steps 3 and 4)
  └─ From origin/rfc5912.txt, in order:
       PKIX1Explicit-2009
       PKIX1Implicit-2009
       AlgorithmInformation-2009
       PKIXAlgs-2009
       PKIX-CommonTypes-2009                         [synta-certificate]

Step 3 — CMS 2009-syntax (unblocks CMSECCAlgs)
  ├─ RFC 5911 CMS 2009 modules                       [synta-certificate]
  └─ RFC 5084 CMS-AES-CCM-and-AES-GCM-2009           [synta-certificate]

Step 4 — Now unblocked
  ├─ Implement CMSECCAlgs-2009-02 (RFC 5753)         [synta-certificate]
  └─ Implement OCSP-2013-08 (RFC 6960)               [synta-certificate]

Step 5 — After ESS (from Step 1)
  └─ Implement PKIXDVCS (RFC 3029)                   [synta-certificate]
```
