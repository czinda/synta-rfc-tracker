# Batch task: implement missing modules in `synta-certificate`

**170 modules** to implement, in dependency order.
**62 ready** (no blocked imports) · **108 blocked** (need dependencies first).

Work through this list top-to-bottom. Each module's detailed task file
is in `gap-report/tasks/<ModuleName>.md`.

---

## Ready to implement (no blocked imports)

| Priority | Module | RFC | Task file |
|----------|--------|-----|-----------|
|  90 | `PKIXTestCertPolicies` | 7229 | [`PKIXTestCertPolicies.md`](PKIXTestCertPolicies.md) |
|  90 | `CertBundle` | 7296 | [`CertBundle.md`](CertBundle.md) |
|  90 | `ACE-88` | 7773 | [`ACE-88.md`](ACE-88.md) |
|  90 | `PKCS5v2-1` | 8018 | [`PKCS5v2-1.md`](PKCS5v2-1.md) |
|  90 | `SecureMimeMessageV3dot1` | 8551 | [`SecureMimeMessageV3dot1.md`](SecureMimeMessageV3dot1.md) |
|  90 | `CborContentTypes` | 8769 | [`CborContentTypes.md`](CborContentTypes.md) |
|  90 | `RuStrongCertsSyntax` | 9215 | [`RuStrongCertsSyntax.md`](RuStrongCertsSyntax.md) |
|  90 | `RPKIManifest` | 9286 | [`RPKIManifest.md`](RPKIManifest.md) |
|  90 | `RPCwithTLS-2021` | 9289 | [`RPCwithTLS-2021.md`](RPCwithTLS-2021.md) |
|  90 | `LogotypeCertExtn` | 9399 | [`LogotypeCertExtn.md`](LogotypeCertExtn.md) |
|  90 | `CERT-IMAGE-MODULE` | 9399 | [`CERT-IMAGE-MODULE.md`](CERT-IMAGE-MODULE.md) |
|  90 | `id-mod-nf-eku` | 9509 | [`id-mod-nf-eku.md`](id-mod-nf-eku.md) |
|  90 | `OCSP-2024-88` | 9654 | [`OCSP-2024-88.md`](OCSP-2024-88.md) |
|  90 | `id-mod-config-update-sc-eku` | 9809 | [`id-mod-config-update-sc-eku.md`](id-mod-config-update-sc-eku.md) |
|  80 | `SMIMERcek` | 3185 | [`SMIMERcek.md`](SMIMERcek.md) |
|  80 | `CryptographicMessageSyntaxAlgorithms` | 3370 | [`CryptographicMessageSyntaxAlgorithms.md`](CryptographicMessageSyntaxAlgorithms.md) |
|  80 | `CMS-RSAES-OAEP` | 3560 | [`CMS-RSAES-OAEP.md`](CMS-RSAES-OAEP.md) |
|  80 | `PKIXqualified88` | 3739 | [`PKIXqualified88.md`](PKIXqualified88.md) |
|  80 | `PKIXproxy88` | 3820 | [`PKIXproxy88.md`](PKIXproxy88.md) |
|  80 | `PKIXpermanentidentifier88` | 4043 | [`PKIXpermanentidentifier88.md`](PKIXpermanentidentifier88.md) |
|  80 | `PKIX1-PSS-OAEP-Algorithms` | 4055 | [`PKIX1-PSS-OAEP-Algorithms.md`](PKIX1-PSS-OAEP-Algorithms.md) |
|  80 | `WarrantyExtn` | 4059 | [`WarrantyExtn.md`](WarrantyExtn.md) |
|  80 | `CMSFirmwareWrapper` | 4108 | [`CMSFirmwareWrapper.md`](CMSFirmwareWrapper.md) |
|  80 | `WLANCertExtn` | 4334 | [`WLANCertExtn.md`](WLANCertExtn.md) |
|  80 | `AcPolicies` | 4476 | [`AcPolicies.md`](AcPolicies.md) |
|  80 | `PKIXSIM` | 4683 | [`PKIXSIM.md`](PKIXSIM.md) |
|  80 | `PKIXServiceNameSAN88` | 4985 | [`PKIXServiceNameSAN88.md`](PKIXServiceNameSAN88.md) |
|  80 | `PKIXServiceNameSAN93` | 4985 | [`PKIXServiceNameSAN93.md`](PKIXServiceNameSAN93.md) |
|  80 | `ERS` | 4998 | [`ERS.md`](ERS.md) |
|  80 | `SCVP` | 5055 | [`SCVP.md`](SCVP.md) |
|  80 | `CMS-AuthEnvelopedData-2007` | 5083 | [`CMS-AuthEnvelopedData-2007.md`](CMS-AuthEnvelopedData-2007.md) |
|  80 | `EnrollmentMessageSyntax` | 5272 | [`EnrollmentMessageSyntax.md`](EnrollmentMessageSyntax.md) |
|  80 | `ipsec` | 5374 | [`ipsec.md`](ipsec.md) |
|  80 | `IBECMS-module` | 5409 | [`IBECMS-module.md`](IBECMS-module.md) |
|  80 | `AttributeCertificateVersion1` | 5652 | [`AttributeCertificateVersion1.md`](AttributeCertificateVersion1.md) |
|  80 | `Hoffman` | 5911 | [`Hoffman.md`](Hoffman.md) |
|  80 | `CryptographicMessageSyntax-2009` | 5911 | [`CryptographicMessageSyntax-2009.md`](CryptographicMessageSyntax-2009.md) |
|  80 | `PKIX-CommonTypes-2009` | 5912 | [`PKIX-CommonTypes-2009.md`](PKIX-CommonTypes-2009.md) |
|  80 | `PKIX-X400Address-2009` | 5912 | [`PKIX-X400Address-2009.md`](PKIX-X400Address-2009.md) |
|  80 | `CMS-Other-RIs-2009-88` | 5940 | [`CMS-Other-RIs-2009-88.md`](CMS-Other-RIs-2009-88.md) |
|  80 | `CMSContentConstraintsCertExtn` | 6010 | [`CMSContentConstraintsCertExtn.md`](CMSContentConstraintsCertExtn.md) |
|  80 | `CMSContentConstraintsCertExtn-88` | 6010 | [`CMSContentConstraintsCertExtn-88.md`](CMSContentConstraintsCertExtn-88.md) |
|  80 | `BinarySigningTimeModule` | 6019 | [`BinarySigningTimeModule.md`](BinarySigningTimeModule.md) |
|  80 | `EnrollmentMessageSyntax-2011-v88` | 6402 | [`EnrollmentMessageSyntax-2011-v88.md`](EnrollmentMessageSyntax-2011-v88.md) |
|  80 | `SENDCertExtns` | 6494 | [`SENDCertExtns.md`](SENDCertExtns.md) |
|  80 | `RPKI-ROA-2023` | 9582 | [`RPKI-ROA-2023.md`](RPKI-ROA-2023.md) |
|  80 | `ExtendedSecurityServices` | 2634 | [`ExtendedSecurityServices.md`](ExtendedSecurityServices.md) |
|  80 | `PKIXTSP` | 3161 | [`PKIXTSP.md`](PKIXTSP.md) |
|  70 | `Dass` | 1507 | [`Dass.md`](Dass.md) |
|  70 | `CCITT` | 1507 | [`CCITT.md`](CCITT.md) |
|  70 | `ETS-ElectronicSignaturePolicies-88syntax` | 3125 | [`ETS-ElectronicSignaturePolicies-88syntax.md`](ETS-ElectronicSignaturePolicies-88syntax.md) |
|  70 | `ETS-ElectronicSignaturePolicies-97Syntax` | 3125 | [`ETS-ElectronicSignaturePolicies-97Syntax.md`](ETS-ElectronicSignaturePolicies-97Syntax.md) |
|  70 | `SASL-9798-3-1988` | 3163 | [`SASL-9798-3-1988.md`](SASL-9798-3-1988.md) |
|  70 | `SASL-9798-3-1997` | 3163 | [`SASL-9798-3-1997.md`](SASL-9798-3-1997.md) |
|  70 | `IPAddrAndASCertExtn` | 3779 | [`IPAddrAndASCertExtn.md`](IPAddrAndASCertExtn.md) |
|  70 | `ContentCollectionModule` | 4073 | [`ContentCollectionModule.md`](ContentCollectionModule.md) |
|  70 | `ExtendedSecurityServices-2006` | 5035 | [`ExtendedSecurityServices-2006.md`](ExtendedSecurityServices-2006.md) |
|  70 | `Appendix` | 5636 | [`Appendix.md`](Appendix.md) |
|  60 | `ipsec` | 4301 | [`ipsec.md`](ipsec.md) |
|  50 | `DSSC` | 5698 | [`DSSC.md`](DSSC.md) |
|  50 | `TrustAnchorInfoModule-88` | 5914 | [`TrustAnchorInfoModule-88.md`](TrustAnchorInfoModule-88.md) |
|  45 | `GSAKMPv1DeRegistrationSA` | 4534 | [`GSAKMPv1DeRegistrationSA.md`](GSAKMPv1DeRegistrationSA.md) |

---

## Blocked (implement dependencies first)

| Priority | Module | RFC | Blocked on | Task file |
|----------|--------|-----|------------|-----------|
|  75 | `ACE-08` | 7773 | `PKIX-CommonTypes-2009` | [`ACE-08.md`](ACE-08.md) |
|  75 | `PrivateKeyValidationAttrV1` | 8479 | `PKIX-CommonTypes-2009` | [`PrivateKeyValidationAttrV1.md`](PrivateKeyValidationAttrV1.md) |
|  75 | `NFTypeCertExtn` | 9310 | `PKIX-CommonTypes-2009` | [`NFTypeCertExtn.md`](NFTypeCertExtn.md) |
|  75 | `DelegatedCredentialExtn` | 9345 | `PKIX-CommonTypes-2009` | [`DelegatedCredentialExtn.md`](DelegatedCredentialExtn.md) |
|  75 | `NoRevAvailExtn` | 9608 | `PKIX-CommonTypes-2009` | [`NoRevAvailExtn.md`](NoRevAvailExtn.md) |
|  75 | `PKCS12-PBMAC1-2023` | 9879 | `PKCS5v2-1` | [`PKCS12-PBMAC1-2023.md`](PKCS12-PBMAC1-2023.md) |
|  65 | `PKIX1Algorithms2008` | 5480 | `PKIX1-PSS-OAEP-Algorithms` | [`PKIX1Algorithms2008.md`](PKIX1Algorithms2008.md) |
|  65 | `CMS-AuthEnvelopedData-2009` | 5911 | `CryptographicMessageSyntax-2009` | [`CMS-AuthEnvelopedData-2009.md`](CMS-AuthEnvelopedData-2009.md) |
|  65 | `TAMP-Protocol-v2-88` | 5934 | `TrustAnchorInfoModule-88` | [`TAMP-Protocol-v2-88.md`](TAMP-Protocol-v2-88.md) |
|  65 | `BinarySigningTimeModule-2010` | 6268 | `PKIX-CommonTypes-2009` | [`BinarySigningTimeModule-2010.md`](BinarySigningTimeModule-2010.md) |
|  65 | `ContentCollectionModule-2010` | 6268 | `PKIX-CommonTypes-2009` | [`ContentCollectionModule-2010.md`](ContentCollectionModule-2010.md) |
|  65 | `PKIXEST-2019` | 8951 | `PKIX-CommonTypes-2009` | [`PKIXEST-2019.md`](PKIXEST-2019.md) |
|  65 | `RpkiSignedChecklist-2022` | 9323 | `IPAddrAndASCertExtn` | [`RpkiSignedChecklist-2022.md`](RpkiSignedChecklist-2022.md) |
|  55 | `PKIXOtherCertsModule` | 5697 | `SCVP` | [`PKIXOtherCertsModule.md`](PKIXOtherCertsModule.md) |
|  55 | `RelatedCertificate` | 9763 | `PKIX-CommonTypes-2009`, `BinarySigningTimeModule` | [`RelatedCertificate.md`](RelatedCertificate.md) |
|  50 | `IPAddrAndASCertExtn-v2` | 8360 | `IPAddrAndASCertExtn` | [`IPAddrAndASCertExtn-v2.md`](IPAddrAndASCertExtn-v2.md) |
|  45 | `ETS-ElectronicSignatureFormats-ExplicitSyntax88` | 5126 | `ExtendedSecurityServices-2006`, `PKIXTSP` | [`ETS-ElectronicSignatureFormats-ExplicitSyntax88.md`](ETS-ElectronicSignatureFormats-ExplicitSyntax88.md) |
|  45 | `LTANS-SCVP-EXTENSION` | 5276 | `SCVP`, `ERS` | [`LTANS-SCVP-EXTENSION.md`](LTANS-SCVP-EXTENSION.md) |
|  45 | `CMSAlgorithmProtectionAttribute` | 6211 | `CryptographicMessageSyntax-2009`, `PKIX-CommonTypes-2009` | [`CMSAlgorithmProtectionAttribute.md`](CMSAlgorithmProtectionAttribute.md) |
|  35 | `TimeStampedDataModule` | 5544 | `PKIXTSP`, `ERS` | [`TimeStampedDataModule.md`](TimeStampedDataModule.md) |
|  45 | `EncryptedKeyPackageModuleV1` | 6032 | `CryptographicMessageSyntax-2009`, `CMS-AuthEnvelopedData-2009` … | [`EncryptedKeyPackageModuleV1.md`](EncryptedKeyPackageModuleV1.md) |
|  45 | `PUBLIC-KEY-SMIME-CAPABILITIES-88` | 6664 | `PKIX1Algorithms2008`, `PKIX1-PSS-OAEP-Algorithms` | [`PUBLIC-KEY-SMIME-CAPABILITIES-88.md`](PUBLIC-KEY-SMIME-CAPABILITIES-88.md) |
|  75 | `HKDF-OID-2019` | 8619 | `AlgorithmInformation-2009` | [`HKDF-OID-2019.md`](HKDF-OID-2019.md) |
|  75 | `CMSORIforPSK-2019` | 8696 | `AlgorithmInformation-2009` | [`CMSORIforPSK-2019.md`](CMSORIforPSK-2019.md) |
|  75 | `CryptographicMessageSyntaxGMACAlgorithms` | 9044 | `AlgorithmInformation-2009` | [`CryptographicMessageSyntaxGMACAlgorithms.md`](CryptographicMessageSyntaxGMACAlgorithms.md) |
|  75 | `PKCS-12RU` | 9548 | `GostR3410-2012-PKISyntax` | [`PKCS-12RU.md`](PKCS-12RU.md) |
|  75 | `CMS-CEK-HKDF-SHA256-Module-2023` | 9709 | `AlgorithmInformation-2009` | [`CMS-CEK-HKDF-SHA256-Module-2023.md`](CMS-CEK-HKDF-SHA256-Module-2023.md) |
|  75 | `X509-ML-DSA-2025` | 9881 | `AlgorithmInformation-2009` | [`X509-ML-DSA-2025.md`](X509-ML-DSA-2025.md) |
|  75 | `X509-ML-KEM-2025` | 9935 | `AlgorithmInformation-2009` | [`X509-ML-KEM-2025.md`](X509-ML-KEM-2025.md) |
|  65 | `CompressedDataContent` | 3274 | `AuthenticationFramework` | [`CompressedDataContent.md`](CompressedDataContent.md) |
|  65 | `PKIXpermanentidentifier93` | 4043 | `InformationFramework` | [`PKIXpermanentidentifier93.md`](PKIXpermanentidentifier93.md) |
|  65 | `SMIMESymmetricKeyDistribution` | 5275 | `CMSAesRsaesOaep` | [`SMIMESymmetricKeyDistribution.md`](SMIMESymmetricKeyDistribution.md) |
|  65 | `CMSAesRsaesOaep-2009` | 5911 | `AlgorithmInformation-2009` | [`CMSAesRsaesOaep-2009.md`](CMSAesRsaesOaep-2009.md) |
|  65 | `CMS-AES-CCM-and-AES-GCM-2009` | 5911 | `AlgorithmInformation-2009` | [`CMS-AES-CCM-and-AES-GCM-2009.md`](CMS-AES-CCM-and-AES-GCM-2009.md) |
|  65 | `ECPrivateKey` | 5915 | `PKIXAlgs-2009` | [`ECPrivateKey.md`](ECPrivateKey.md) |
|  65 | `CompressedDataContent-2010` | 6268 | `AlgorithmInformation-2009` | [`CompressedDataContent-2010.md`](CompressedDataContent-2010.md) |
|  65 | `HMAC-2010` | 6268 | `AlgorithmInformation-2009` | [`HMAC-2010.md`](HMAC-2010.md) |
|  65 | `CMS-AuthEnvelopedData-2010` | 6268 | `CMS-AES-CCM-and-AES-GCM-2009` | [`CMS-AuthEnvelopedData-2010.md`](CMS-AuthEnvelopedData-2010.md) |
|  65 | `AlgorithmInformation-2009` | 5912 | `PKIX1Implicit-2009` | [`AlgorithmInformation-2009.md`](AlgorithmInformation-2009.md) |
|  55 | `KeyPackageReceiptAndErrorModuleV2` | 7191 | `PKIX-CommonTypes-2009`, `PKIX1Explicit-2009` | [`KeyPackageReceiptAndErrorModuleV2.md`](KeyPackageReceiptAndErrorModuleV2.md) |
|  55 | `PKIXNaiRealm08` | 7585 | `PKIX1Explicit-2009`, `PKIX1Implicit-2009` | [`PKIXNaiRealm08.md`](PKIXNaiRealm08.md) |
|  55 | `TLS-Feature-Module-2015` | 7633 | `PKIX1Explicit-2009`, `PKIX-CommonTypes-2009` | [`TLS-Feature-Module-2015.md`](TLS-Feature-Module-2015.md) |
|  55 | `Mod-EST-Alt-Challenge` | 7894 | `PKIX1Explicit-2009`, `PKIX-CommonTypes-2009` | [`Mod-EST-Alt-Challenge.md`](Mod-EST-Alt-Challenge.md) |
|  55 | `KMAttributes2012` | 7906 | `CMSFirmwareWrapper-2009`, `ExtendedSecurityServices-2009` … | [`KMAttributes2012.md`](KMAttributes2012.md) |
|  55 | `TN-Module-2016` | 8226 | `PKIX1Explicit-2009`, `PKIX-CommonTypes-2009` | [`TN-Module-2016.md`](TN-Module-2016.md) |
|  55 | `Safecurves-pkix-18` | 8410 | `AlgorithmInformation-2009`, `PKIX1-PSS-OAEP-Algorithms-2009` … | [`Safecurves-pkix-18.md`](Safecurves-pkix-18.md) |
|  55 | `CMSECDHAlgs-2017` | 8418 | `CryptographicMessageSyntaxAlgorithms-2009`, `AlgorithmInformation-2009` … | [`CMSECDHAlgs-2017.md`](CMSECDHAlgs-2017.md) |
|  55 | `HashedRootKeyCertExtn` | 8649 | `PKIX1-PSS-OAEP-Algorithms-2009`, `PKIX-CommonTypes-2009` | [`HashedRootKeyCertExtn.md`](HashedRootKeyCertExtn.md) |
|  55 | `PKIXAlgsForSHAKE-2019` | 8692 | `AlgorithmInformation-2009`, `PKIXAlgs-2009` | [`PKIXAlgsForSHAKE-2019.md`](PKIXAlgsForSHAKE-2019.md) |
|  55 | `CMSAlgsForSHAKE-2019` | 8702 | `AlgorithmInformation-2009`, `PKIXAlgs-2009` … | [`CMSAlgsForSHAKE-2019.md`](CMSAlgsForSHAKE-2019.md) |
|  55 | `ANIMA-ACP-2020` | 8994 | `PKIX1Implicit-2009`, `PKIX1Explicit-2009` | [`ANIMA-ACP-2020.md`](ANIMA-ACP-2020.md) |
|  55 | `MASAURLExtnModule-2016` | 8995 | `PKIX-CommonTypes-2009`, `PKIX1Explicit-2009` | [`MASAURLExtnModule-2016.md`](MASAURLExtnModule-2016.md) |
|  55 | `EnhancedJWTClaimConstraints-2021` | 9118 | `PKIX1Explicit-2009`, `PKIX-CommonTypes-2009` | [`EnhancedJWTClaimConstraints-2021.md`](EnhancedJWTClaimConstraints-2021.md) |
|  55 | `form` | 9162 | `PKIX-CommonTypes-2009`, `PKIX1Explicit-2009` | [`form.md`](form.md) |
|  55 | `ERS-2021` | 9169 | `AlgorithmInformation-2009`, `PKIX-CommonTypes-2009` | [`ERS-2021.md`](ERS-2021.md) |
|  55 | `LTANS-SCVP-EXTENSION-2021` | 9169 | `SCVP-2009`, `ERS-2021` | [`LTANS-SCVP-EXTENSION-2021.md`](LTANS-SCVP-EXTENSION-2021.md) |
|  55 | `DTN-TCPCLv4-2021` | 9174 | `PKIX1Implicit-2009`, `PKIX1Explicit-2009` | [`DTN-TCPCLv4-2021.md`](DTN-TCPCLv4-2021.md) |
|  55 | `LogotypeCertExtn-2022` | 9399 | `PKIX-CommonTypes-2009`, `AlgorithmInformation-2009` | [`LogotypeCertExtn-2022.md`](LogotypeCertExtn-2022.md) |
|  55 | `OCSP-2024-08` | 9654 | `PKIX-CommonTypes-2009`, `AlgorithmInformation-2009` … | [`OCSP-2024-08.md`](OCSP-2024-08.md) |
|  55 | `SHA3-OIDs-2023` | 9688 | `AlgorithmInformation-2009`, `PKIXAlgs-2009` … | [`SHA3-OIDs-2023.md`](SHA3-OIDs-2023.md) |
|  55 | `CMS-RSA-KEM-2023` | 9690 | `AlgorithmInformation-2009`, `CMSAesRsaesOaep-2009` … | [`CMS-RSA-KEM-2023.md`](CMS-RSA-KEM-2023.md) |
|  55 | `X509-SHBS-2024` | 9802 | `AlgorithmInformation-2009`, `MTS-HashSig-2013` | [`X509-SHBS-2024.md`](X509-SHBS-2024.md) |
|  55 | `ML-DSA-Module-2024` | 9882 | `AlgorithmInformation-2009`, `X509-ML-DSA-2024` | [`ML-DSA-Module-2024.md`](ML-DSA-Module-2024.md) |
|  55 | `PrivateKeyPossessionStatement-2025` | 9883 | `PKIX-CommonTypes-2009`, `PKIX1Explicit-2009` | [`PrivateKeyPossessionStatement-2025.md`](PrivateKeyPossessionStatement-2025.md) |
|  55 | `CRITemplateModule` | 9908 | `PKIX1Explicit-2009`, `PKIX-CommonTypes-2009` … | [`CRITemplateModule.md`](CRITemplateModule.md) |
|  55 | `X509-SLH-DSA-Module-2025` | 9909 | `AlgorithmInformation-2009`, `SLH-DSA-Module-2024` | [`X509-SLH-DSA-Module-2025.md`](X509-SLH-DSA-Module-2025.md) |
|  55 | `CMS-ML-KEM-2024` | 9936 | `AlgorithmInformation-2009`, `HKDF-OID-2019` … | [`CMS-ML-KEM-2024.md`](CMS-ML-KEM-2024.md) |
|  55 | `PrivateKeyInfoContentTypes` | 9939 | `CryptographicMessageSyntax-2009`, `AsymmetricKeyPackageModuleV1` | [`PrivateKeyInfoContentTypes.md`](PrivateKeyInfoContentTypes.md) |
|  45 | `NADF-SCHEMA` | 1218 | `InformationFramework`, `SelectedAttributeTypes` … | [`NADF-SCHEMA.md`](NADF-SCHEMA.md) |
|  45 | `SpkmGssTokens` | 2025 | `InformationFramework`, `AuthenticationFramework` | [`SpkmGssTokens.md`](SpkmGssTokens.md) |
|  45 | `PKIXqualified97` | 3739 | `UsefulDefinitions`, `UpperBounds` … | [`PKIXqualified97.md`](PKIXqualified97.md) |
|  45 | `ETS-ElectronicSignatureFormats-ExplicitSyntax97` | 5126 | `ExtendedSecurityServices-2006`, `PKIXTSP` … | [`ETS-ElectronicSignatureFormats-ExplicitSyntax97.md`](ETS-ElectronicSignatureFormats-ExplicitSyntax97.md) |
|  45 | `CMSECCAlgs-2009-88` | 5753 | `PKIX1-PSS-OAEP-Algorithms`, `PKIX1Algorithms2008` … | [`CMSECCAlgs-2009-88.md`](CMSECCAlgs-2009-88.md) |
|  45 | `CryptographicMessageSyntaxAlgorithms-2009` | 5911 | `AlgorithmInformation-2009`, `PKIXAlgs-2009` … | [`CryptographicMessageSyntaxAlgorithms-2009.md`](CryptographicMessageSyntaxAlgorithms-2009.md) |
|  45 | `SecureMimeMessageV3dot1-2009` | 5911 | `AlgorithmInformation-2009`, `PKIX-CommonTypes-2009` … | [`SecureMimeMessageV3dot1-2009.md`](SecureMimeMessageV3dot1-2009.md) |
|  45 | `CMSFirmwareWrapper-2009` | 5911 | `PKIX1Implicit-2009`, `CryptographicMessageSyntax-2009` | [`CMSFirmwareWrapper-2009.md`](CMSFirmwareWrapper-2009.md) |
|  45 | `ERS` | 5911 | `PKIX-CommonTypes`, `AlgorithmInformation-2009` | [`ERS.md`](ERS.md) |
|  45 | `ExtendedSecurityServices-2009` | 5911 | `PKIX-CommonTypes-2009`, `AlgorithmInformation-2009` … | [`ExtendedSecurityServices-2009.md`](ExtendedSecurityServices-2009.md) |
|  45 | `SMIMESymmetricKeyDistribution-2009` | 5911 | `AlgorithmInformation-2009`, `PKIX1Implicit-2009` … | [`SMIMESymmetricKeyDistribution-2009.md`](SMIMESymmetricKeyDistribution-2009.md) |
|  45 | `OCSP-2009` | 5912 | `PKIX-CommonTypes-2009`, `AlgorithmInformation-2009` … | [`OCSP-2009.md`](OCSP-2009.md) |
|  45 | `PKIXAlgs-2009` | 5912 | `AlgorithmInformation-2009`, `PKIX1-PSS-OAEP-Algorithms-2009` | [`PKIXAlgs-2009.md`](PKIXAlgs-2009.md) |
|  45 | `AttributeCertificateVersion1-2009` | 5912 | `AlgorithmInformation-2009`, `PKIX-CommonTypes-2009` … | [`AttributeCertificateVersion1-2009.md`](AttributeCertificateVersion1-2009.md) |
|  45 | `PKIX1-PSS-OAEP-Algorithms-2009` | 5912 | `AlgorithmInformation-2009`, `PKIXAlgs-2009` | [`PKIX1-PSS-OAEP-Algorithms-2009.md`](PKIX1-PSS-OAEP-Algorithms-2009.md) |
|  45 | `PKIXCMP-2009` | 5912 | `PKIX-CommonTypes-2009`, `AlgorithmInformation-2009` … | [`PKIXCMP-2009.md`](PKIXCMP-2009.md) |
|  45 | `PKIXCRMF-2009` | 5912 | `PKIX-CommonTypes-2009`, `AlgorithmInformation-2009` … | [`PKIXCRMF-2009.md`](PKIXCRMF-2009.md) |
|  45 | `SCVP-2009` | 5912 | `PKIX-CommonTypes-2009`, `AlgorithmInformation-2009` … | [`SCVP-2009.md`](SCVP-2009.md) |
|  45 | `EnrollmentMessageSyntax-2009` | 5912 | `PKIX-CommonTypes-2009`, `AlgorithmInformation-2009` … | [`EnrollmentMessageSyntax-2009.md`](EnrollmentMessageSyntax-2009.md) |
|  45 | `PKIXAttributeCertificate-2009` | 5912 | `PKIX-CommonTypes-2009`, `AlgorithmInformation-2009` … | [`PKIXAttributeCertificate-2009.md`](PKIXAttributeCertificate-2009.md) |
|  45 | `PKIX1Explicit-2009` | 5912 | `PKIX-CommonTypes-2009`, `AlgorithmInformation-2009` … | [`PKIX1Explicit-2009.md`](PKIX1Explicit-2009.md) |
|  45 | `PKIX1Implicit-2009` | 5912 | `PKIX-CommonTypes-2009`, `PKIX1Explicit-2009` | [`PKIX1Implicit-2009.md`](PKIX1Implicit-2009.md) |
|  45 | `ClearanceConstraints` | 5913 | `PKIXAttributeCertificate-2009`, `PKIX-CommonTypes-2009` | [`ClearanceConstraints.md`](ClearanceConstraints.md) |
|  45 | `TAMP-Protocol-v2` | 5934 | `TrustAnchorInfoModule`, `AlgorithmInformation-2009` … | [`TAMP-Protocol-v2.md`](TAMP-Protocol-v2.md) |
|  45 | `CMS-Other-RIs-2009-02` | 5940 | `OCSP-2009`, `CryptographicMessageSyntax-2009` | [`CMS-Other-RIs-2009-02.md`](CMS-Other-RIs-2009-02.md) |
|  45 | `AsymmetricKeyPackageModuleV1` | 5958 | `CryptographicMessageSyntax-2009`, `PKIX-CommonTypes-2009` … | [`AsymmetricKeyPackageModuleV1.md`](AsymmetricKeyPackageModuleV1.md) |
|  45 | `IPAddrAndASCertExtn-2010` | 6268 | `PKIX1Explicit-2009`, `PKIX-CommonTypes-2009` | [`IPAddrAndASCertExtn-2010.md`](IPAddrAndASCertExtn-2010.md) |
|  45 | `WLANCertExtn-2010` | 6268 | `PKIX-CommonTypes-2009`, `PKIX1Explicit-2009` … | [`WLANCertExtn-2010.md`](WLANCertExtn-2010.md) |
|  45 | `MultipleSignatures-2010` | 6268 | `PKIX-CommonTypes-2009`, `ExtendedSecurityServices-2009` | [`MultipleSignatures-2010.md`](MultipleSignatures-2010.md) |
|  45 | `EnrollmentMessageSyntax-2011-v08` | 6402 | `PKIX-CommonTypes-2009`, `AlgorithmInformation-2009` … | [`EnrollmentMessageSyntax-2011-v08.md`](EnrollmentMessageSyntax-2011-v08.md) |
|  45 | `PUBLIC-KEY-SMIME-CAPABILITIES` | 6664 | `AlgorithmInformation-2009`, `PKIXAlgs-2009` … | [`PUBLIC-KEY-SMIME-CAPABILITIES.md`](PUBLIC-KEY-SMIME-CAPABILITIES.md) |
|  45 | `DH-Sign` | 6955 | `AlgorithmInformation-2009`, `PKIXAlgs-2009` … | [`DH-Sign.md`](DH-Sign.md) |
|  45 | `CMSECCAlgs-2009-02` | 5753 | `PKIXAlgs-2009`, `PKIX1-PSS-OAEP-Algorithms-2009` … | [`CMSECCAlgs-2009-02.md`](CMSECCAlgs-2009-02.md) |
|  45 | `OCSP-2013-08` | 6960 | `PKIX-CommonTypes-2009`, `AlgorithmInformation-2009` … | [`OCSP-2013-08.md`](OCSP-2013-08.md) |
|  35 | `Gost28147-89-ParamSetSyntax` | 4357 | `Cryptographic-Gost-Useful-Definitions`, `Gost28147-89-EncryptionSyntax` | [`Gost28147-89-ParamSetSyntax.md`](Gost28147-89-ParamSetSyntax.md) |
|  35 | `GostR3410-94-ParamSetSyntax` | 4357 | `Cryptographic-Gost-Useful-Definitions`, `GostR3410-94-PKISyntax` | [`GostR3410-94-ParamSetSyntax.md`](GostR3410-94-ParamSetSyntax.md) |
|  35 | `MUDURLExtnModule-2016` | 8520 | `PKIX-CommonTypes-2009`, `PKIXCRMF-2009` … | [`MUDURLExtnModule-2016.md`](MUDURLExtnModule-2016.md) |
|  35 | `PKIXDVCS` | 3029 | `ExtendedSecurityServices`, `SecureMimeMessageV3` | [`PKIXDVCS.md`](PKIXDVCS.md) |
|  30 | `GSAKMPv1RegistrationSA` | 4534 | `PolicyToken` | [`GSAKMPv1RegistrationSA.md`](GSAKMPv1RegistrationSA.md) |
|  30 | `GenericDataSA` | 4534 | `PolicyToken` | [`GenericDataSA.md`](GenericDataSA.md) |

---

## Implementation notes

- All modules in this batch target the `synta-certificate` crate.
- See individual task files for per-module steps.
- Run `cargo test -p synta-certificate` after each module.
- Update `gap-report/missing.json` status after each successful implementation.