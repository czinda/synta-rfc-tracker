# Synta implementer task index

Generated: 2026-04-09T06:16:11.433397+00:00  
Synta: `feature/combined` @ `bb1e940609114685280d6bfc9e15573dab78a170`

This directory contains one task file per missing ASN.1 module and one
batch file per target synta crate.

**Start here:** pick a batch file for the crate you want to work on,
or pick individual task files by priority below.

## By crate (batch files)

| Crate | Modules | Batch file |
|-------|---------|------------|
| `synta-certificate` | 151 | [batch-synta-certificate.md](batch-synta-certificate.md) |
| `synta-new` | 75 | [batch-synta-new.md](batch-synta-new.md) |
| `synta-krb5` | 1 | [batch-synta-krb5.md](batch-synta-krb5.md) |

## By priority (top 20 ready to implement)

| Priority | Module | RFC | Crate | Task |
|----------|--------|-----|-------|------|
|  90 | `KeyPackageReceiptAndErrorModuleV2` | 7191 | `synta-certificate` | [KeyPackageReceiptAndErrorModuleV2.md](KeyPackageReceiptAndErrorModuleV2.md) |
|  90 | `CertBundle` | 7296 | `synta-certificate` | [CertBundle.md](CertBundle.md) |
|  90 | `PKIXNaiRealm08` | 7585 | `synta-certificate` | [PKIXNaiRealm08.md](PKIXNaiRealm08.md) |
|  90 | `ACE-08` | 7773 | `synta-certificate` | [ACE-08.md](ACE-08.md) |
|  90 | `Mod-EST-Alt-Challenge` | 7894 | `synta-certificate` | [Mod-EST-Alt-Challenge.md](Mod-EST-Alt-Challenge.md) |
|  90 | `TN-Module-2016` | 8226 | `synta-certificate` | [TN-Module-2016.md](TN-Module-2016.md) |
|  90 | `KerberosV5-PK-INIT-Agility-SPEC` | 8636 | `synta-krb5` | [KerberosV5-PK-INIT-Agility-SPEC.md](KerberosV5-PK-INIT-Agility-SPEC.md) |
|  90 | `HashedRootKeyCertExtn` | 8649 | `synta-certificate` | [HashedRootKeyCertExtn.md](HashedRootKeyCertExtn.md) |
|  90 | `PKIXAlgsForSHAKE-2019` | 8692 | `synta-certificate` | [PKIXAlgsForSHAKE-2019.md](PKIXAlgsForSHAKE-2019.md) |
|  90 | `ANIMA-ACP-2020` | 8994 | `synta-certificate` | [ANIMA-ACP-2020.md](ANIMA-ACP-2020.md) |
|  90 | `MASAURLExtnModule-2016` | 8995 | `synta-certificate` | [MASAURLExtnModule-2016.md](MASAURLExtnModule-2016.md) |
|  90 | `EnhancedJWTClaimConstraints-2021` | 9118 | `synta-certificate` | [EnhancedJWTClaimConstraints-2021.md](EnhancedJWTClaimConstraints-2021.md) |
|  90 | `form` | 9162 | `synta-certificate` | [form.md](form.md) |
|  90 | `ERS-2021` | 9169 | `synta-certificate` | [ERS-2021.md](ERS-2021.md) |
|  90 | `DTN-TCPCLv4-2021` | 9174 | `synta-certificate` | [DTN-TCPCLv4-2021.md](DTN-TCPCLv4-2021.md) |
|  90 | `RuStrongCertsSyntax` | 9215 | `synta-certificate` | [RuStrongCertsSyntax.md](RuStrongCertsSyntax.md) |
|  90 | `LogotypeCertExtn-2022` | 9399 | `synta-certificate` | [LogotypeCertExtn-2022.md](LogotypeCertExtn-2022.md) |
|  90 | `id-mod-nf-eku` | 9509 | `synta-certificate` | [id-mod-nf-eku.md](id-mod-nf-eku.md) |
|  90 | `SHA3-OIDs-2023` | 9688 | `synta-certificate` | [SHA3-OIDs-2023.md](SHA3-OIDs-2023.md) |
|  90 | `id-mod-config-update-sc-eku` | 9809 | `synta-certificate` | [id-mod-config-update-sc-eku.md](id-mod-config-update-sc-eku.md) |

*… and 119 more ready modules (see batch files)*

## Summary

- **139** modules ready to implement (all imports satisfied)
- **88** modules blocked on missing dependencies
- **227** total missing modules