# Synta ASN.1 Gap Report

**Generated:** 2026-04-09T06:16:11.433397+00:00  
**Synta:** `feature/combined` @ `bb1e940609114685280d6bfc9e15573dab78a170`  
**RFCs scanned:** 9970 (687 with ASN.1, 882 modules total)

## Coverage summary

| Status | Modules |
|--------|---------|
| Covered in synta       |    62 |
| Approved (pending impl)|     3 |
| Missing (not in synta) |   223 |
| Partial                |     4 |
| Superseded by newer RFC|    69 |
| Out-of-scope (MIBs)    |   514 |
| Rejected (won't implement) |    10 |

## Changes since previous run

Previous: `main` @ `e4bf3ad15e764c5454b421ec6cc79919d3f2493f`

**Newly covered** (20):
  - `CMS-CEK-HKDF-SHA256-Module-2023`
  - `CMSORIforPSK-2019`
  - `CryptographicMessageSyntax-2009`
  - `CryptographicMessageSyntaxGMACAlgorithms`
  - `DelegatedCredentialExtn`
  - `HKDF-OID-2019`
  - `NFTypeCertExtn`
  - `NoRevAvailExtn`
  - `OCSP-2024-08`
  - `OCSP-2024-88`
  - `PKCS12-PBMAC1-2023`
  - `PKIX1-PSS-OAEP-Algorithms-2009`
  - `PrivateKeyValidationAttrV1`
  - `RPCwithTLS-2021`
  - `RPKIManifest`
  - `SLH-DSA-Module-2024`
  - `SecureMimeMessageV3dot1`
  - `TLS-Feature-Module-2015`
  - `X509-ML-DSA-2025`
  - `X509-ML-KEM-2025`

## Top missing modules (by priority)

| Priority | Module | RFC | Area | Imports OK | Suggested crate |
|----------|--------|-----|------|------------|-----------------|
|  90 | `KeyPackageReceiptAndErrorModuleV2` | 7191 | security | ✓ | `synta-certificate` |
|  90 | `CertBundle` | 7296 | security | ✓ | `synta-certificate` |
|  90 | `PKIXNaiRealm08` | 7585 | security | ✓ | `synta-certificate` |
|  90 | `ACE-08` | 7773 | security | ✓ | `synta-certificate` |
|  90 | `Mod-EST-Alt-Challenge` | 7894 | security | ✓ | `synta-certificate` |
|  90 | `TN-Module-2016` | 8226 | security | ✓ | `synta-certificate` |
|  90 | `KerberosV5-PK-INIT-Agility-SPEC` | 8636 | security | ✓ | `synta-krb5` |
|  90 | `HashedRootKeyCertExtn` | 8649 | security | ✓ | `synta-certificate` |
|  90 | `PKIXAlgsForSHAKE-2019` | 8692 | security | ✓ | `synta-certificate` |
|  90 | `ANIMA-ACP-2020` | 8994 | security | ✓ | `synta-certificate` |
|  90 | `MASAURLExtnModule-2016` | 8995 | security | ✓ | `synta-certificate` |
|  90 | `EnhancedJWTClaimConstraints-2021` | 9118 | security | ✓ | `synta-certificate` |
|  90 | `form` | 9162 | security | ✓ | `synta-certificate` |
|  90 | `ERS-2021` | 9169 | security | ✓ | `synta-certificate` |
|  90 | `DTN-TCPCLv4-2021` | 9174 | security | ✓ | `synta-certificate` |
|  90 | `RuStrongCertsSyntax` | 9215 | security | ✓ | `synta-certificate` |
|  90 | `LogotypeCertExtn-2022` | 9399 | security | ✓ | `synta-certificate` |
|  90 | `id-mod-nf-eku` | 9509 | security | ✓ | `synta-certificate` |
|  90 | `SHA3-OIDs-2023` | 9688 | security | ✓ | `synta-certificate` |
|  90 | `id-mod-config-update-sc-eku` | 9809 | security | ✓ | `synta-certificate` |
|  90 | `PrivateKeyPossessionStatement-2025` | 9883 | security | ✓ | `synta-certificate` |
|  90 | `CRITemplateModule` | 9908 | security | ✓ | `synta-certificate` |
|  90 | `X509-SLH-DSA-Module-2025` | 9909 | security | ✓ | `synta-certificate` |
|  80 | `SMIMERcek` | 3185 | security | ✓ | `synta-certificate` |
|  80 | `CryptographicMessageSyntaxAlgorithms` | 3370 | security | ✓ | `synta-certificate` |
|  80 | `CMS-RSAES-OAEP` | 3560 | security | ✓ | `synta-certificate` |
|  80 | `PKIXqualified88` | 3739 | security | ✓ | `synta-certificate` |
|  80 | `PKIXproxy88` | 3820 | security | ✓ | `synta-certificate` |
|  80 | `PKIXpermanentidentifier88` | 4043 | security | ✓ | `synta-certificate` |
|  80 | `PKIX1-PSS-OAEP-Algorithms` | 4055 | security | ✓ | `synta-certificate` |

*… and 193 more (see missing.json)*

## Implementation order

**Ready to implement** (all imports satisfied): 137 modules  
**Blocked** (needs dependency first): 86 modules

Top 10 ready to implement:
  - `KeyPackageReceiptAndErrorModuleV2` (RFC 7191, priority 90)
  - `CertBundle` (RFC 7296, priority 90)
  - `PKIXNaiRealm08` (RFC 7585, priority 90)
  - `ACE-08` (RFC 7773, priority 90)
  - `Mod-EST-Alt-Challenge` (RFC 7894, priority 90)
  - `TN-Module-2016` (RFC 8226, priority 90)
  - `KerberosV5-PK-INIT-Agility-SPEC` (RFC 8636, priority 90)
  - `HashedRootKeyCertExtn` (RFC 8649, priority 90)
  - `PKIXAlgsForSHAKE-2019` (RFC 8692, priority 90)
  - `ANIMA-ACP-2020` (RFC 8994, priority 90)

## Missing modules by technology area

| Area | Missing |
|------|---------|
| security | 119 |
| applications | 50 |
| ops | 33 |
| uncategorized | 7 |
| routing | 6 |
| internet | 3 |
| transport | 3 |
| realtime | 2 |

## Already covered in synta

| Module | RFC | Synta crate | Schema file |
|--------|-----|-------------|-------------|
| `GSSAPI` | 1507 | `synta-krb5` | `GSSAPI.asn1` |
| `ExtendedSecurityServices` | 2634 | `synta-certificate` | `ESS.asn1` |
| `GSS-API` | 2743 | `synta-krb5` | `GSS-API.asn1` |
| `PKCS-9` | 2985 | `synta-certificate` | `PKCS9.asn1` |
| `PKCS-10` | 2986 | `synta-certificate` | `PKCS10-CSR.asn1` |
| `PKIXTSP` | 3161 | `synta-certificate` | `PKIXTSP.asn1` |
| `PKIX1Algorithms88` | 3279 | `synta-certificate` | `PKIXAlgs.asn1` |
| `KerberosV5Spec2` | 4120 | `synta-krb5` | `KerberosV5.asn1` |
| `GSS-API` | 4121 | `synta-krb5` | `GSS-API.asn1` |
| `SPNEGOASNOneSpec` | 4178 | `synta-krb5` | `GssapiSpnego.asn1` |
| `PKIXCRMF-2005` | 4211 | `synta-certificate` | `CRMF.asn1` |
| `KerberosV5-PK-INIT-SPEC` | 4556 | `synta-certificate` | `PKINIT.asn1` |
| `PKIX1Explicit88` | 5280 | `synta-certificate` | `X509-Certificate.asn1` |
| `PKIX1Implicit88` | 5280 | `synta-certificate` | `X509-Certificate.asn1` |
| `CryptographicMessageSyntax2004` | 5652 | `synta-certificate` | `CMS-RFC5652.asn1` |
| `PKIXAttributeCertificate-2008` | 5755 | `synta-certificate` | `AttributeCertificate.asn1` |
| `CryptographicMessageSyntax-2009` | 5911 | `synta-certificate` | `CryptographicMessageSyntax-2009.asn1` |
| `PKIX-CommonTypes-2009` | 5912 | `synta-certificate` | `PKIX-CommonTypes-2009.asn1` |
| `AlgorithmInformation-2009` | 5912 | `synta-certificate` | `AlgorithmInformation-2009.asn1` |
| `PKCS-10` | 5912 | `synta-certificate` | `PKCS10-CSR.asn1` |
| `PKIXAlgs-2009` | 5912 | `synta-certificate` | `PKIXAlgs-2009.asn1` |
| `PKIX1-PSS-OAEP-Algorithms-2009` | 5912 | `synta-certificate` | `PKIX1-PSS-OAEP-Algorithms-2009.asn1` |
| `PKIX1Explicit-2009` | 5912 | `synta-certificate` | `PKIX1Explicit-2009.asn1` |
| `PKIX1Implicit-2009` | 5912 | `synta-certificate` | `PKIX1Implicit-2009.asn1` |
| `KerberosPreauthFramework` | 6113 | `synta-krb5` | `KerberosPreauthFramework.asn1` |
| `CryptographicMessageSyntax-2010` | 6268 | `synta-certificate` | `CMS-2010.asn1` |
| `OTPKerberos` | 6560 | `synta-krb5` | `OTPKerberos.asn1` |
| `OCSP-2013-88` | 6960 | `synta-certificate` | `OCSP.asn1` |
| `GSS-API` | 7055 | `synta-krb5` | `GSS-API.asn1` |
| `PKIXTestCertPolicies` | 7229 | `synta-certificate` | `PKIXTestCertPolicies.asn1` |
| `PKCS-12` | 7292 | `synta-certificate` | `PKCS12.asn1` |
| `TLS-Feature-Module-2015` | 7633 | `synta-certificate` | `TLS-Feature-Module-2015.asn1` |
| `KerberosV5CAMMAC` | 7751 | `synta-krb5` | `KerberosV5CAMMAC.asn1` |
| `ACE-88` | 7773 | `synta-certificate` | `ACE-88.asn1` |
| `PKCS-1` | 8017 | `synta-certificate` | `PKCS1.asn1` |
| `PKCS5v2-1` | 8018 | `synta-certificate` | `PKCS5v2-1.asn1` |
| `KerberosV5AuthenticationIndicators` | 8129 | `synta-krb5` | `KerberosV5AuthenticationIndicators.asn1` |
| `PrivateKeyValidationAttrV1` | 8479 | `synta-certificate` | `PrivateKeyValidationAttrV1.asn1` |
| `SecureMimeMessageV3dot1` | 8551 | `synta-certificate` | `SecureMimeMessageV3dot1.asn1` |
| `HKDF-OID-2019` | 8619 | `synta-certificate` | `HKDF-OID-2019.asn1` |
| `CMSORIforPSK-2019` | 8696 | `synta-certificate` | `CMSORIforPSK-2019.asn1` |
| `CborContentTypes` | 8769 | `synta-certificate` | `CborContentTypes.asn1` |
| `CryptographicMessageSyntaxGMACAlgorithms` | 9044 | `synta-certificate` | `CryptographicMessageSyntaxGMACAlgorithms.asn1` |
| `RPKIManifest` | 9286 | `synta-certificate` | `RPKIManifest.asn1` |
| `RPCwithTLS-2021` | 9289 | `synta-certificate` | `RPCwithTLS-2021.asn1` |
| `NFTypeCertExtn` | 9310 | `synta-certificate` | `NFTypeCertExtn.asn1` |
| `DelegatedCredentialExtn` | 9345 | `synta-certificate` | `DelegatedCredentialExtn.asn1` |
| `LogotypeCertExtn` | 9399 | `synta-certificate` | `LogotypeCertExtn.asn1` |
| `CERT-IMAGE-MODULE` | 9399 | `synta-certificate` | `CERT-IMAGE-MODULE.asn1` |
| `KerberosV5SPAKE` | 9588 | `synta-krb5` | `KerberosV5SPAKE.asn1` |
| `NoRevAvailExtn` | 9608 | `synta-certificate` | `NoRevAvailExtn.asn1` |
| `KEMAlgorithmInformation-2023` | 9629 | `synta-certificate` | `KEMAlgorithmInformation.asn1` |
| `CMS-KEMRecipientInfo-2023` | 9629 | `synta-certificate` | `CMS-KEM.asn1` |
| `OCSP-2024-88` | 9654 | `synta-certificate` | `OCSP-2024-88.asn1` |
| `OCSP-2024-08` | 9654 | `synta-certificate` | `OCSP-2024-08.asn1` |
| `CMS-CEK-HKDF-SHA256-Module-2023` | 9709 | `synta-certificate` | `CMS-CEK-HKDF-SHA256-Module-2023.asn1` |
| `PKIXCMP-2023` | 9810 | `synta-certificate` | `CMP.asn1` |
| `SLH-DSA-Module-2024` | 9814 | `synta-certificate` | `SLH-DSA-Module-2024.asn1` |
| `PKCS12-PBMAC1-2023` | 9879 | `synta-certificate` | `PKCS12-PBMAC1-2023.asn1` |
| `X509-ML-DSA-2025` | 9881 | `synta-certificate` | `X509-ML-DSA-2025.asn1` |
| `SignatureAlgorithmNone` | 9925 | `synta-certificate` | `RFC9925-UnsignedCert.asn1` |
| `X509-ML-KEM-2025` | 9935 | `synta-certificate` | `X509-ML-KEM-2025.asn1` |

## Approved for implementation

These modules have been explicitly approved; they remain in the missing/partial work queue and their task files are ready for the synta-implementer agent.

| Priority | Module | RFC | Crate | Approved | Reason |
|----------|--------|-----|-------|----------|--------|
|  90 | `CertBundle` | 7296 | `synta-certificate` | 2026-04-06 | Approved for implementation in synta. |
|  90 | `KerberosV5-PK-INIT-Agility-SPEC` | 8636 | `synta-krb5` | 2026-04-06 | Approved for implementation in synta. |
|  70 | `IDUP-GSS-API` | 2479 | `synta-new` | 2026-04-07 | Approved for implementation in synta-new. RFC 2479 Internet Standard; all imports satisfied. |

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
