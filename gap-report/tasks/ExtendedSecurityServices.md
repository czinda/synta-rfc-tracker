# Task: implement `ExtendedSecurityServices` in synta

**Status:** partial  
**Priority:** 80  
**RFC:** 2634 (`origin/rfc2634.txt`)  
**Area:** security  
**Target crate:** `synta-certificate`  

*Some types already implemented in synta source*

## 1. Source

The ASN.1 module is in `origin/rfc2634.txt`.

The `asn1-extractor` agent has not yet run for this RFC. Extract the `ExtendedSecurityServices … DEFINITIONS … BEGIN … END` block from `origin/rfc2634.txt` manually (the module name appears within a few lines of the `DEFINITIONS` keyword).

## 2. IMPORTS

| Imported types | From module | Synta crate |
|----------------|-------------|-------------|
|  | `CryptographicMessageSyntax` | `synta-certificate` *(via alias → `CMS-2009`)* |
|  | `PKIX1Implicit88` | `synta-certificate` *(via alias → `X509-Certificate`)* |
|  | `CertificateExtensions` | `synta-certificate` *(via alias → `X509-Certificate`)* |

## 3. Implementation steps

Add to the **existing** `synta-certificate` crate.

### 3a. Copy the schema

Copy (or symlink) the extracted schema to `synta/asn1/ExtendedSecurityServices.asn1`.

### 3b. Wire code generation in `build.rs`

Open `synta-certificate/build.rs` and add an entry following the existing pattern:

```rust
println!("cargo:rerun-if-changed={}", asn1_dir.join("ExtendedSecurityServices.asn1").display());
```

Then add the schema to the `schemas` slice:

```rust
("ExtendedSecurityServices.asn1", "extended_security_services_generated.rs"),
```

### 3c. Include generated types in `lib.rs`

In `synta-certificate/src/lib.rs` (or the appropriate sub-module), add:

```rust
include!(concat!(env!("OUT_DIR"), "/extended_security_services_generated.rs"));
```

### 3d. Resolve IMPORT type paths

If the generated code references types from another synta crate, ensure that crate is listed in `Cargo.toml` and that `build.rs` rewrites the imported module name to the correct Rust path (see `imported_type_lifetimes` in `CodeGenConfig`).

### 3e. Build

```bash
cargo build -p synta-certificate
```

Fix any compilation errors. Common issues:
- Missing lifetime `'a` on borrowed types → add to `imported_type_lifetimes`.
- Unresolved import → verify the FROM module name matches the synta coverage map.

### 3f. Add a roundtrip test

```rust
#[test]
fn roundtrip_extended_security_services() {
    // Use a DER example from the RFC appendix or construct a minimal valid value.
    // let der: &[u8] = &[/* ... */];
    // let parsed = ExtendedSecurityServices::decode(der).unwrap();
    // assert_eq!(der, parsed.encode_to_vec().unwrap().as_slice());
    todo!("add DER example from RFC 2634");
}
```

### 3g. Run tests

```bash
cargo test -p synta-certificate
```

## 4. Mark as done

After all tests pass, update `gap-report/missing.json`:
set `"status": "implemented"` on the entry for `ExtendedSecurityServices`.
Record the git commit hash in `"synta_commit"` on the same entry.