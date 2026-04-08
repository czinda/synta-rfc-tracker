# Synta ASN.1 Gap Report

**Generated:** 2026-04-07T13:47:11.745909+00:00  
**Synta:** `main` @ `1bf6e87b2f20b43fc4098a1eea8194dd738caff4`  
**RFCs scanned:** 9970 (687 with ASN.1, 882 modules total)

## Coverage summary

| Status | Modules |
|--------|---------|
| Covered in synta       |    21 |
| Approved (pending impl)|    14 |
| Missing (not in synta) |   262 |
| Partial                |     6 |
| Superseded by newer RFC|    69 |
| Out-of-scope (MIBs)    |   514 |
| Rejected (won't implement) |    10 |

## Top missing modules (by priority)

| Priority | Module | RFC | Area | Imports OK | Suggested crate |
|----------|--------|-----|------|------------|-----------------|
|  90 | `PKIXTestCertPolicies` | 7229 | security | ✓ | `synta-certificate` |
|  90 | `CertBundle` | 7296 | security | ✓ | `synta-certificate` |
|  90 | `KerberosV5CAMMAC` | 7751 | security | ✓ | `synta-krb5` |
|  90 | `ACE-88` | 7773 | security | ✓ | `synta-certificate` |
|  90 | `PKCS5v2-1` | 8018 | security | ✓ | `synta-certificate` |
|  90 | `KerberosV5AuthenticationIndicators` | 8129 | security | ✓ | `synta-krb5` |
|  90 | `SecureMimeMessageV3dot1` | 8551 | security | ✓ | `synta-certificate` |
|  90 | `KerberosV5-PK-INIT-Agility-SPEC` | 8636 | security | ✓ | `synta-krb5` |
|  90 | `CborContentTypes` | 8769 | security | ✓ | `synta-certificate` |
|  90 | `RuStrongCertsSyntax` | 9215 | security | ✓ | `synta-certificate` |
|  90 | `RPKIManifest` | 9286 | security | ✓ | `synta-certificate` |
|  90 | `RPCwithTLS-2021` | 9289 | security | ✓ | `synta-certificate` |
|  90 | `LogotypeCertExtn` | 9399 | security | ✓ | `synta-certificate` |
|  90 | `CERT-IMAGE-MODULE` | 9399 | security | ✓ | `synta-certificate` |
|  90 | `id-mod-nf-eku` | 9509 | security | ✓ | `synta-certificate` |
|  90 | `OCSP-2024-88` | 9654 | security | ✓ | `synta-certificate` |
|  90 | `id-mod-config-update-sc-eku` | 9809 | security | ✓ | `synta-certificate` |
|  80 | `SMIMERcek` | 3185 | security | ✓ | `synta-certificate` |
|  80 | `CryptographicMessageSyntaxAlgorithms` | 3370 | security | ✓ | `synta-certificate` |
|  80 | `CMS-RSAES-OAEP` | 3560 | security | ✓ | `synta-certificate` |
|  80 | `PKIXqualified88` | 3739 | security | ✓ | `synta-certificate` |
|  80 | `PKIXproxy88` | 3820 | security | ✓ | `synta-certificate` |
|  80 | `PKIXpermanentidentifier88` | 4043 | security | ✓ | `synta-certificate` |
|  80 | `PKIX1-PSS-OAEP-Algorithms` | 4055 | security | ✓ | `synta-certificate` |
|  80 | `WarrantyExtn` | 4059 | security | ✓ | `synta-certificate` |
|  80 | `CMSFirmwareWrapper` | 4108 | security | ✓ | `synta-certificate` |
|  80 | `GSS-API` | 4121 | security | ✓ | `synta-krb5` |
|  80 | `WLANCertExtn` | 4334 | security | ✓ | `synta-certificate` |
|  80 | `AcPolicies` | 4476 | security | ✓ | `synta-certificate` |
|  80 | `PKIXSIM` | 4683 | security | ✓ | `synta-certificate` |

*… and 232 more (see missing.json)*

## Implementation order

**Ready to implement** (all imports satisfied): 113 modules  
**Blocked** (needs dependency first): 149 modules

Top 10 ready to implement:
  - `PKIXTestCertPolicies` (RFC 7229, priority 90)
  - `CertBundle` (RFC 7296, priority 90)
  - `KerberosV5CAMMAC` (RFC 7751, priority 90)
  - `ACE-88` (RFC 7773, priority 90)
  - `PKCS5v2-1` (RFC 8018, priority 90)
  - `KerberosV5AuthenticationIndicators` (RFC 8129, priority 90)
  - `SecureMimeMessageV3dot1` (RFC 8551, priority 90)
  - `KerberosV5-PK-INIT-Agility-SPEC` (RFC 8636, priority 90)
  - `CborContentTypes` (RFC 8769, priority 90)
  - `RuStrongCertsSyntax` (RFC 9215, priority 90)

## Missing modules by technology area

| Area | Missing |
|------|---------|
| security | 153 |
| applications | 52 |
| ops | 34 |
| routing | 8 |
| uncategorized | 7 |
| internet | 3 |
| transport | 3 |
| realtime | 2 |

## Already covered in synta

| Module | RFC | Synta crate | Schema file |
|--------|-----|-------------|-------------|
| `PKCS-9` | 2985 | `synta-certificate` | `PKCS9.asn1` |
| `PKCS-10` | 2986 | `synta-certificate` | `PKCS10-CSR.asn1` |
| `PKIX1Algorithms88` | 3279 | `synta-certificate` | `PKIXAlgs.asn1` |
| `KerberosV5Spec2` | 4120 | `synta-krb5` | `KerberosV5.asn1` |
| `SPNEGOASNOneSpec` | 4178 | `synta-krb5` | `GssapiSpnego.asn1` |
| `PKIXCRMF-2005` | 4211 | `synta-certificate` | `CRMF.asn1` |
| `KerberosV5-PK-INIT-SPEC` | 4556 | `synta-certificate` | `PKINIT.asn1` |
| `PKIX1Explicit88` | 5280 | `synta-certificate` | `X509-Certificate.asn1` |
| `PKIX1Implicit88` | 5280 | `synta-certificate` | `X509-Certificate.asn1` |
| `CryptographicMessageSyntax2004` | 5652 | `synta-certificate` | `CMS-RFC5652.asn1` |
| `PKIXAttributeCertificate-2008` | 5755 | `synta-certificate` | `AttributeCertificate.asn1` |
| `PKCS-10` | 5912 | `synta-certificate` | `PKCS10-CSR.asn1` |
| `KerberosPreauthFramework` | 6113 | `synta-krb5` | `KerberosFast.asn1` |
| `CryptographicMessageSyntax-2010` | 6268 | `synta-certificate` | `CMS-2010.asn1` |
| `OCSP-2013-88` | 6960 | `synta-certificate` | `OCSP.asn1` |
| `PKCS-12` | 7292 | `synta-certificate` | `PKCS12.asn1` |
| `PKCS-1` | 8017 | `synta-certificate` | `PKCS1.asn1` |
| `KEMAlgorithmInformation-2023` | 9629 | `synta-certificate` | `KEMAlgorithmInformation.asn1` |
| `CMS-KEMRecipientInfo-2023` | 9629 | `synta-certificate` | `CMS-KEM.asn1` |
| `PKIXCMP-2023` | 9810 | `synta-certificate` | `CMP.asn1` |
| `SignatureAlgorithmNone` | 9925 | `synta-certificate` | `RFC9925-UnsignedCert.asn1` |

## Approved for implementation

These modules have been explicitly approved; they remain in the missing/partial work queue and their task files are ready for the synta-implementer agent.

| Priority | Module | RFC | Crate | Approved | Reason |
|----------|--------|-----|-------|----------|--------|
|  90 | `ACE-88` | 7773 | `synta-certificate` | 2026-04-06 | Approved for implementation in synta-certificate. RFC 7773 Internet Standard; X.509 authentication context certificate extension, no import dependencies. |
|  90 | `CERT-IMAGE-MODULE` | 9399 | `synta-certificate` | 2026-04-06 | Approved for implementation in synta-certificate. RFC 9399 Internet Standard; certificate logotype/image extension with no import dependencies. |
|  90 | `CborContentTypes` | 8769 | `synta-certificate` | 2026-04-06 | Approved for implementation in synta-certificate. RFC 8769 Internet Standard; CBOR content type OIDs for CMS, all imports satisfied. |
|  90 | `CertBundle` | 7296 | `synta-certificate` | 2026-04-06 | Approved for implementation in synta. |
|  90 | `KerberosV5-PK-INIT-Agility-SPEC` | 8636 | `synta-krb5` | 2026-04-06 | Approved for implementation in synta. |
|  90 | `KerberosV5AuthenticationIndicators` | 8129 | `synta-krb5` | 2026-04-06 | Approved for implementation in synta-krb5. RFC 8129 Internet Standard; Kerberos authentication indicator extension, no import dependencies. |
|  90 | `KerberosV5CAMMAC` | 7751 | `synta-krb5` | 2026-04-06 | Approved for implementation in synta-krb5. RFC 7751 Internet Standard; Kerberos CAMMAC authorization data container, imports KerberosV5Spec2 already in synta-krb5. |
|  80 | `GSS-API` | 4121 | `synta-krb5` | 2026-04-07 | Approved for implementation in synta-certificate. RFC 4121 Internet Standard; all imports satisfied. |
|  80 | `OTPKerberos` | 6560 | `synta-krb5` | 2026-04-07 | Approved for implementation in synta-krb5. RFC 6560 Internet Standard; all imports satisfied. |
|  70 | `GSSAPI` | 1507 | `synta-krb5` | 2026-04-07 | Approved for implementation in synta-certificate. RFC 1507 Experimental; all imports satisfied. |
|  70 | `IDUP-GSS-API` | 2479 | `synta-new` | 2026-04-07 | Approved for implementation in synta-new. RFC 2479 Internet Standard; all imports satisfied. |
|  65 | `KerberosV5SPAKE` | 9588 | `synta-krb5` | 2026-04-07 | Approved for implementation in synta-krb5. RFC 9588 Internet Standard; all imports satisfied. |
|  55 | `GSS-API` | 2743 | `synta-krb5` | 2026-04-07 | Approved for implementation in synta-certificate. RFC 4121 Internet Standard; all imports satisfied. |
|  55 | `GSS-API` | 7055 | `synta-krb5` | 2026-04-07 | Approved for implementation in synta-certificate. RFC 4121 Internet Standard; all imports satisfied. |

## Rejected modules

These modules have explicit rejection decisions recorded in `scripts/rejections.json` and are excluded from missing/partial reports.

| Module | RFC | Status | Decided | Reason |
|--------|-----|--------|---------|--------|
| `straintViolation` | 1142 | `scanner-artefact` | 2026-04-06 | Not a real ASN.1 module. The scanner extracted a truncated token from IS-IS (RFC 1142) prose adjacent to a DEFINITIONS keyword. No such module exists in the RFC. |
| `OIM-Module` | 1214 | `out-of-scope` | 2026-04-06 | RFC 1214 OSI Internet Management MIB (1991, Historic status). No modern relevance. |
| `Lightweight-Directory-Access-Protocol` | 1777 | `deferred` | 2026-04-06 | LDAPv2 (RFC 1777) is Historic status; modern LDAP is RFC 4511 (LDAPv3). Revisit if LDAPv3 support is added. |
| `MHS-DS-Definitions` | 1801 | `out-of-scope` | 2026-04-06 | X.400 Message Handling System (RFC 1801) — 1995-era legacy protocol with no active consumers. Not in synta's roadmap. |
| `COPS-PR-SPPI` | 3159 | `out-of-scope` | 2026-04-07 | SPPI is an SMI-derived policy language, not standard ASN.1. Ops area; no relevance to synta X.509/Kerberos/CMS scope. |
| `identified` | 3318 | `out-of-scope` | 2026-04-06 | RFC 3318 Framework PIB uses SNMP COPS-PR SPPI, not standard ASN.1. Niche management protocol outside synta's scope. |
| `GostR3410-EncryptionSyntax` | 4490 | `out-of-scope` | 2026-04-07 | GOST R 34.10 encryption syntax; outside synta scope. |
| `GostR3410-94-SignatureSyntax` | 4490 | `out-of-scope` | 2026-04-07 | GOST R 34.10-94 Russian national signature standard; outside synta scope. |
| `GostR3410-2001-SignatureSyntax` | 4490 | `out-of-scope` | 2026-04-07 | GOST R 34.10-2001 Russian national signature standard; outside synta scope. |
| `GostR3410-2012-PKISyntax` | 9215 | `out-of-scope` | 2026-04-06 | Outside synta's intended scope; will not implement. |
