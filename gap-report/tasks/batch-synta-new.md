# Batch task: implement missing modules in `synta-new`

**89 modules** to implement, in dependency order.
**44 ready** (no blocked imports) · **45 blocked** (need dependencies first).

Work through this list top-to-bottom. Each module's detailed task file
is in `gap-report/tasks/<ModuleName>.md`.

---

## Ready to implement (no blocked imports)

| Priority | Module | RFC | Task file |
|----------|--------|-----|-----------|
|  80 | `scrypt-0` | 7914 | [`scrypt-0.md`](scrypt-0.md) |
|  80 | `Wilson` | 8494 | [`Wilson.md`](Wilson.md) |
|  80 | `DocSignEKU` | 9336 | [`DocSignEKU.md`](DocSignEKU.md) |
|  80 | `id-mod-im-eku` | 9734 | [`id-mod-im-eku.md`](id-mod-im-eku.md) |
|  70 | `MIXER` | 2156 | [`MIXER.md`](MIXER.md) |
|  70 | `MIXER-MAPPINGS` | 2157 | [`MIXER-MAPPINGS.md`](MIXER-MAPPINGS.md) |
|  70 | `the` | 2188 | [`the.md`](the.md) |
|  70 | `IDUP-GSS-API` | 2479 | [`IDUP-GSS-API.md`](IDUP-GSS-API.md) |
|  70 | `EMSD-SubmissionAndDeliveryProtocol` | 2524 | [`EMSD-SubmissionAndDeliveryProtocol.md`](EMSD-SubmissionAndDeliveryProtocol.md) |
|  70 | `MEDIA-GATEWAY-CONTROL` | 3525 | [`MEDIA-GATEWAY-CONTROL.md`](MEDIA-GATEWAY-CONTROL.md) |
|  70 | `CamelliaEncryptionAlgorithmInCMS` | 3657 | [`CamelliaEncryptionAlgorithmInCMS.md`](CamelliaEncryptionAlgorithmInCMS.md) |
|  70 | `SeedEncryptionAlgorithmInCMS` | 4010 | [`SeedEncryptionAlgorithmInCMS.md`](SeedEncryptionAlgorithmInCMS.md) |
|  70 | `Cryptographic-Gost-Useful-Definitions` | 4357 | [`Cryptographic-Gost-Useful-Definitions.md`](Cryptographic-Gost-Useful-Definitions.md) |
|  70 | `CMS-AES-CCM-and-AES-GCM` | 5084 | [`CMS-AES-CCM-and-AES-GCM.md`](CMS-AES-CCM-and-AES-GCM.md) |
|  70 | `IBCS` | 5091 | [`IBCS.md`](IBCS.md) |
|  70 | `IBEARCH-module` | 5408 | [`IBEARCH-module.md`](IBEARCH-module.md) |
|  70 | `AESKeyWrapWithPad-88` | 5649 | [`AESKeyWrapWithPad-88.md`](AESKeyWrapWithPad-88.md) |
|  70 | `MultipleSignatures-2008` | 5752 | [`MultipleSignatures-2008.md`](MultipleSignatures-2008.md) |
|  65 | `BGPSECEKU` | 8209 | [`BGPSECEKU.md`](BGPSECEKU.md) |
|  60 | `NTP` | 1165 | [`NTP.md`](NTP.md) |
|  60 | `SIGNEDOPERATIONS` | 2649 | [`SIGNEDOPERATIONS.md`](SIGNEDOPERATIONS.md) |
|  60 | `DOMSECSyntax` | 3183 | [`DOMSECSyntax.md`](DOMSECSyntax.md) |
|  55 | `RFC1085-PS` | 1085 | [`RFC1085-PS.md`](RFC1085-PS.md) |
|  55 | `MIME-MHS-MAPPINGS` | 1494 | [`MIME-MHS-MAPPINGS.md`](MIME-MHS-MAPPINGS.md) |
|  55 | `AriaModesOfOperation` | 5794 | [`AriaModesOfOperation.md`](AriaModesOfOperation.md) |
|  50 | `CALL-PRIORITY` | 4190 | [`CALL-PRIORITY.md`](CALL-PRIORITY.md) |
|  50 | `SIPDomainCertExtn` | 5924 | [`SIPDomainCertExtn.md`](SIPDomainCertExtn.md) |
|  45 | `SNMPv2-SMI` | 2578 | [`SNMPv2-SMI.md`](SNMPv2-SMI.md) |
|  45 | `McCloghrie` | 3159 | [`McCloghrie.md`](McCloghrie.md) |
|  45 | `Chan` | 3317 | [`Chan.md`](Chan.md) |
|  45 | `SNMPv3MessageSyntax` | 3412 | [`SNMPv3MessageSyntax.md`](SNMPv3MessageSyntax.md) |
|  45 | `USMSecurityParametersSyntax` | 3414 | [`USMSecurityParametersSyntax.md`](USMSecurityParametersSyntax.md) |
|  45 | `SNMPv2-PDU` | 3416 | [`SNMPv2-PDU.md`](SNMPv2-PDU.md) |
|  45 | `PolicyToken` | 4534 | [`PolicyToken.md`](PolicyToken.md) |
|  35 | `RFC1065-SMI` | 1065 | [`RFC1065-SMI.md`](RFC1065-SMI.md) |
|  35 | `RFC1155-SMI` | 1155 | [`RFC1155-SMI.md`](RFC1155-SMI.md) |
|  35 | `COMMUNITY-BASED-SNMPv2` | 1901 | [`COMMUNITY-BASED-SNMPv2.md`](COMMUNITY-BASED-SNMPv2.md) |
|  35 | `NMRG-SMING-SNMP-MAPPING` | 3781 | [`NMRG-SMING-SNMP-MAPPING.md`](NMRG-SMING-SNMP-MAPPING.md) |
|  30 | `RFC1155-SMI` | — | [`RFC1155-SMI.md`](RFC1155-SMI.md) |
|  30 | `SNMPv2-SMI` | — | [`SNMPv2-SMI.md`](SNMPv2-SMI.md) |
|  30 | `SNMPv3MessageSyntax` | — | [`SNMPv3MessageSyntax.md`](SNMPv3MessageSyntax.md) |
|  30 | `USMSecurityParametersSyntax` | — | [`USMSecurityParametersSyntax.md`](USMSecurityParametersSyntax.md) |
|  30 | `SNMPv2-PDU` | — | [`SNMPv2-PDU.md`](SNMPv2-PDU.md) |
|  30 | `Top-Syntax` | 1214 | [`Top-Syntax.md`](Top-Syntax.md) |

---

## Blocked (implement dependencies first)

| Priority | Module | RFC | Blocked on | Task file |
|----------|--------|-----|------------|-----------|
|  55 | `POSTSCRIPT-MAPPINGS` | 2160 | `MIXER-MAPPINGS` | [`POSTSCRIPT-MAPPINGS.md`](POSTSCRIPT-MAPPINGS.md) |
|  55 | `EMSD-InterpersonalMessaging1995` | 2524 | `EMSD-SubmissionAndDeliveryProtocol` | [`EMSD-InterpersonalMessaging1995.md`](EMSD-InterpersonalMessaging1995.md) |
|  55 | `Gost28147-89-EncryptionSyntax` | 4357 | `Cryptographic-Gost-Useful-Definitions` | [`Gost28147-89-EncryptionSyntax.md`](Gost28147-89-EncryptionSyntax.md) |
|  55 | `GostR3411-94-DigestSyntax` | 4357 | `Cryptographic-Gost-Useful-Definitions` | [`GostR3411-94-DigestSyntax.md`](GostR3411-94-DigestSyntax.md) |
|  30 | `SNMPv2-TC` | 2579 | `SNMPv2-SMI` | [`SNMPv2-TC.md`](SNMPv2-TC.md) |
|  30 | `SNMPv2-CONF` | 2580 | `SNMPv2-SMI` | [`SNMPv2-CONF.md`](SNMPv2-CONF.md) |
|  15 | `RFC1157-SNMP` | — | `RFC1155-SMI` | [`RFC1157-SNMP.md`](RFC1157-SNMP.md) |
|  15 | `SNMPv2-TC` | — | `SNMPv2-SMI` | [`SNMPv2-TC.md`](SNMPv2-TC.md) |
|  15 | `SNMPv2-CONF` | — | `SNMPv2-SMI` | [`SNMPv2-CONF.md`](SNMPv2-CONF.md) |
|  15 | `RFC1067-SNMP` | 1067 | `RFC1065-SMI` | [`RFC1067-SNMP.md`](RFC1067-SNMP.md) |
|  15 | `CMOT` | 1095 | `RFC1065-SMI` | [`CMOT.md`](CMOT.md) |
|  15 | `RFC1098-SNMP` | 1098 | `RFC1065-SMI` | [`RFC1098-SNMP.md`](RFC1098-SNMP.md) |
|  15 | `RFC1157-SNMP` | 1157 | `RFC1155-SMI` | [`RFC1157-SNMP.md`](RFC1157-SNMP.md) |
|  35 | `GostR3411-94-ParamSetSyntax` | 4357 | `Cryptographic-Gost-Useful-Definitions`, `Gost28147-89-EncryptionSyntax` … | [`GostR3411-94-ParamSetSyntax.md`](GostR3411-94-ParamSetSyntax.md) |
|  35 | `GostR3410-94-PKISyntax` | 4357 | `Cryptographic-Gost-Useful-Definitions`, `Gost28147-89-EncryptionSyntax` … | [`GostR3410-94-PKISyntax.md`](GostR3410-94-PKISyntax.md) |
|  35 | `GostR3410-2001-PKISyntax` | 4357 | `Cryptographic-Gost-Useful-Definitions`, `Gost28147-89-EncryptionSyntax` … | [`GostR3410-2001-PKISyntax.md`](GostR3410-2001-PKISyntax.md) |
|  35 | `IPV6-TC` | 8096 | `SNMPv2-SMI`, `SNMPv2-TC` | [`IPV6-TC.md`](IPV6-TC.md) |
|  10 | `HCNUM-TC` | 2856 | `SNMPv2-SMI`, `SNMPv2-TC` | [`HCNUM-TC.md`](HCNUM-TC.md) |
|  10 | `DIFFSERV-DSCP-TC` | 3289 | `SNMPv2-SMI`, `SNMPv2-TC` | [`DIFFSERV-DSCP-TC.md`](DIFFSERV-DSCP-TC.md) |
|  10 | `SNMPv2-TM` | 3417 | `SNMPv2-SMI`, `SNMPv2-TC` | [`SNMPv2-TM.md`](SNMPv2-TM.md) |
|   0 | `SMUX` | 1227 | `RFC1155-SMI`, `RFC1157-SNMP` | [`SMUX.md`](SMUX.md) |
|  -5 | `SNMPv2-TM` | — | `SNMPv2-SMI`, `SNMPv2-TC` | [`SNMPv2-TM.md`](SNMPv2-TM.md) |
|  35 | `GostR3410-2001-ParamSetSyntax` | 4357 | `Cryptographic-Gost-Useful-Definitions`, `GostR3410-2001-PKISyntax` | [`GostR3410-2001-ParamSetSyntax.md`](GostR3410-2001-ParamSetSyntax.md) |
|  65 | `mod-SMimeSecureHeadersV1` | 7508 | `SecureMimeMessageV3dot1` | [`mod-SMimeSecureHeadersV1.md`](mod-SMimeSecureHeadersV1.md) |
|  65 | `ResourceRecord` | 7958 | `SelectedAttributeTypes` | [`ResourceRecord.md`](ResourceRecord.md) |
|  65 | `CMS-AEADChaCha20Poly1305` | 8103 | `AlgorithmInformation-2009` | [`CMS-AEADChaCha20Poly1305.md`](CMS-AEADChaCha20Poly1305.md) |
|  65 | `MTS-HashSig-2013` | 9708 | `AlgorithmInformation-2009` | [`MTS-HashSig-2013.md`](MTS-HashSig-2013.md) |
|  65 | `SLH-DSA-Module-2024` | 9814 | `AlgorithmInformation-2009` | [`SLH-DSA-Module-2024.md`](SLH-DSA-Module-2024.md) |
|  55 | `CMSAesRsaesOaep` | 3565 | `PKIXExplicit88` | [`CMSAesRsaesOaep.md`](CMSAesRsaesOaep.md) |
|  55 | `AESKeyWrapWithPad-02` | 5649 | `AlgorithmInformation-2009` | [`AESKeyWrapWithPad-02.md`](AESKeyWrapWithPad-02.md) |
|  45 | `LAMPS-EaiAddresses-2016` | 9598 | `PKIX1Implicit-2009`, `PKIX1Explicit-2009` | [`LAMPS-EaiAddresses-2016.md`](LAMPS-EaiAddresses-2016.md) |
|  45 | `RPKISignedTrustAnchorList-2021` | 9691 | `CryptographicMessageSyntax-2009`, `PKIX1Explicit-2009` | [`RPKISignedTrustAnchorList-2021.md`](RPKISignedTrustAnchorList-2021.md) |
|  35 | `DeviceOwnerAttribute-2008` | 5916 | `PKIX-CommonTypes-2009`, `InformationFramework` | [`DeviceOwnerAttribute-2008.md`](DeviceOwnerAttribute-2008.md) |
|  35 | `ClearanceSponsorAttribute-2008` | 5917 | `PKIX-CommonTypes-2009`, `SelectedAttributeTypes` | [`ClearanceSponsorAttribute-2008.md`](ClearanceSponsorAttribute-2008.md) |
|  35 | `MD5-HASH-EXPERIMENT` | 6210 | `CryptographicMessageSyntax-2009`, `PKIX-CommonTypes-2009` | [`MD5-HASH-EXPERIMENT.md`](MD5-HASH-EXPERIMENT.md) |
|  30 | `IPAddrAndASCertExtn-2010v2` | 8360 | `PKIX1Explicit-2009`, `PKIX-CommonTypes-2009` … | [`IPAddrAndASCertExtn-2010v2.md`](IPAddrAndASCertExtn-2010v2.md) |
|  20 | `SymmetricKeyPackageModulev1` | 6031 | `PKIX-CommonTypes-2009`, `CryptographicMessageSyntax-2009` | [`SymmetricKeyPackageModulev1.md`](SymmetricKeyPackageModulev1.md) |
|  20 | `PSKCAttributesModule` | 6031 | `PKIX-CommonTypes-2009`, `BinarySigningTimeModule` … | [`PSKCAttributesModule.md`](PSKCAttributesModule.md) |
|  15 | `TrustAnchorInfoModule` | 5914 | `PKIX1Explicit-2009`, `PKIX1Implicit-2009` … | [`TrustAnchorInfoModule.md`](TrustAnchorInfoModule.md) |
|  10 | `RFC-1303` | 1303 | `RFC1155-SMI`, `RFC1213-MIB` | [`RFC-1303.md`](RFC-1303.md) |
|  10 | `FourBSD-ISODE` | 1303 | `RFC-1303`, `RFCxxxx-MIB` … | [`FourBSD-ISODE.md`](FourBSD-ISODE.md) |
|  10 | `HOST-RESOURCES-TYPES` | 2790 | `SNMPv2-SMI`, `HOST-RESOURCES-MIB` | [`HOST-RESOURCES-TYPES.md`](HOST-RESOURCES-TYPES.md) |
|  10 | `capability` | 3571 | `COPS-PR-SPPI`, `SNMPv2-TC` … | [`capability.md`](capability.md) |
|  10 | `ETHER-WIS` | 3637 | `SNMPv2-SMI`, `IF-MIB` … | [`ETHER-WIS.md`](ETHER-WIS.md) |
|  10 | `GSAKMPv1RekeySA` | 4534 | `GSAKMPv1RegistrationSA`, `PolicyToken` | [`GSAKMPv1RekeySA.md`](GSAKMPv1RekeySA.md) |

---

## Implementation notes

- All modules in this batch target the `synta-new` crate.
- See individual task files for per-module steps.
- Run `cargo test -p synta-new` after each module.
- Update `gap-report/missing.json` status after each successful implementation.