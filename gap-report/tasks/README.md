# Synta implementer task index

Generated: 2026-04-07T13:47:11.745909+00:00  
Synta: `main` @ `1bf6e87b2f20b43fc4098a1eea8194dd738caff4`

This directory contains one task file per missing ASN.1 module and one
batch file per target synta crate.

**Start here:** pick a batch file for the crate you want to work on,
or pick individual task files by priority below.

## By crate (batch files)

| Crate | Modules | Batch file |
|-------|---------|------------|
| `synta-certificate` | 170 | [batch-synta-certificate.md](batch-synta-certificate.md) |
| `synta-new` | 89 | [batch-synta-new.md](batch-synta-new.md) |
| `synta-krb5` | 9 | [batch-synta-krb5.md](batch-synta-krb5.md) |

## By priority (top 20 ready to implement)

| Priority | Module | RFC | Crate | Task |
|----------|--------|-----|-------|------|
|  90 | `PKIXTestCertPolicies` | 7229 | `synta-certificate` | [PKIXTestCertPolicies.md](PKIXTestCertPolicies.md) |
|  90 | `CertBundle` | 7296 | `synta-certificate` | [CertBundle.md](CertBundle.md) |
|  90 | `KerberosV5CAMMAC` | 7751 | `synta-krb5` | [KerberosV5CAMMAC.md](KerberosV5CAMMAC.md) |
|  90 | `ACE-88` | 7773 | `synta-certificate` | [ACE-88.md](ACE-88.md) |
|  90 | `PKCS5v2-1` | 8018 | `synta-certificate` | [PKCS5v2-1.md](PKCS5v2-1.md) |
|  90 | `KerberosV5AuthenticationIndicators` | 8129 | `synta-krb5` | [KerberosV5AuthenticationIndicators.md](KerberosV5AuthenticationIndicators.md) |
|  90 | `SecureMimeMessageV3dot1` | 8551 | `synta-certificate` | [SecureMimeMessageV3dot1.md](SecureMimeMessageV3dot1.md) |
|  90 | `KerberosV5-PK-INIT-Agility-SPEC` | 8636 | `synta-krb5` | [KerberosV5-PK-INIT-Agility-SPEC.md](KerberosV5-PK-INIT-Agility-SPEC.md) |
|  90 | `CborContentTypes` | 8769 | `synta-certificate` | [CborContentTypes.md](CborContentTypes.md) |
|  90 | `RuStrongCertsSyntax` | 9215 | `synta-certificate` | [RuStrongCertsSyntax.md](RuStrongCertsSyntax.md) |
|  90 | `RPKIManifest` | 9286 | `synta-certificate` | [RPKIManifest.md](RPKIManifest.md) |
|  90 | `RPCwithTLS-2021` | 9289 | `synta-certificate` | [RPCwithTLS-2021.md](RPCwithTLS-2021.md) |
|  90 | `LogotypeCertExtn` | 9399 | `synta-certificate` | [LogotypeCertExtn.md](LogotypeCertExtn.md) |
|  90 | `CERT-IMAGE-MODULE` | 9399 | `synta-certificate` | [CERT-IMAGE-MODULE.md](CERT-IMAGE-MODULE.md) |
|  90 | `id-mod-nf-eku` | 9509 | `synta-certificate` | [id-mod-nf-eku.md](id-mod-nf-eku.md) |
|  90 | `OCSP-2024-88` | 9654 | `synta-certificate` | [OCSP-2024-88.md](OCSP-2024-88.md) |
|  90 | `id-mod-config-update-sc-eku` | 9809 | `synta-certificate` | [id-mod-config-update-sc-eku.md](id-mod-config-update-sc-eku.md) |
|  80 | `SMIMERcek` | 3185 | `synta-certificate` | [SMIMERcek.md](SMIMERcek.md) |
|  80 | `CryptographicMessageSyntaxAlgorithms` | 3370 | `synta-certificate` | [CryptographicMessageSyntaxAlgorithms.md](CryptographicMessageSyntaxAlgorithms.md) |
|  80 | `CMS-RSAES-OAEP` | 3560 | `synta-certificate` | [CMS-RSAES-OAEP.md](CMS-RSAES-OAEP.md) |

*… and 95 more ready modules (see batch files)*

## Summary

- **115** modules ready to implement (all imports satisfied)
- **153** modules blocked on missing dependencies
- **268** total missing modules