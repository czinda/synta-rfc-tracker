# Task: implement `CMSECCAlgs-2009-88` in synta

**Status:** missing  
**Priority:** 45  
**RFC:** 5753 (`origin/rfc5753.txt`)  
**Area:** security  
**Target crate:** `synta-certificate`  

> **BLOCKED** — implement these missing dependencies first:
> - `PKIX1-PSS-OAEP-Algorithms`
> - `PKIX1Algorithms2008`
> - `CryptographicMessageSyntaxAlgorithms`
> - `CMSAesRsaesOaep`
> - `CMS-AES-CCM-and-AES-GCM`

*Blocked by 5 missing import(s): PKIX1-PSS-OAEP-Algorithms, PKIX1Algorithms2008, CryptographicMessageSyntaxAlgorithms…*

## 1. Source

The ASN.1 module is in `origin/rfc5753.txt`.

The `asn1-extractor` agent has not yet run for this RFC. Extract the `CMSECCAlgs-2009-88 … DEFINITIONS … BEGIN … END` block from `origin/rfc5753.txt` manually (the module name appears within a few lines of the `DEFINITIONS` keyword).

## 2. IMPORTS

| Imported types | From module | Synta crate |
|----------------|-------------|-------------|
|  | `PKIX1Explicit88` | `synta-certificate` *(via alias → `X509-Certificate`)* |
|  | `CryptographicMessageSyntax2004` | `synta-certificate` |
|  | `PKIX1-PSS-OAEP-Algorithms` | **MISSING** |
|  | `PKIX1Algorithms2008` | **MISSING** |
|  | `CryptographicMessageSyntaxAlgorithms` | **MISSING** |
|  | `CMSAesRsaesOaep` | **MISSING** |
|  | `CMS-AES-CCM-and-AES-GCM` | **MISSING** |

Modules marked **MISSING** must be implemented before this task. Find their task files in `gap-report/tasks/` and complete them first.

## 3. Implementation steps

Add to the **existing** `synta-certificate` crate.

### 3a. Copy the schema

Copy (or symlink) the extracted schema to `synta/asn1/CMSECCAlgs-2009-88.asn1`.

### 3b. Wire code generation in `build.rs`

Open `synta-certificate/build.rs` and add an entry following the existing pattern:

```rust
println!("cargo:rerun-if-changed={}", asn1_dir.join("CMSECCAlgs-2009-88.asn1").display());
```

Then add the schema to the `schemas` slice:

```rust
("CMSECCAlgs-2009-88.asn1", "cmseccalgs_2009_88_generated.rs"),
```

### 3c. Include generated types in `lib.rs`

In `synta-certificate/src/lib.rs` (or the appropriate sub-module), add:

```rust
include!(concat!(env!("OUT_DIR"), "/cmseccalgs_2009_88_generated.rs"));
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
fn roundtrip_cmseccalgs_2009_88() {
    // Use a DER example from the RFC appendix or construct a minimal valid value.
    // let der: &[u8] = &[/* ... */];
    // let parsed = CMSECCAlgs-2009-88::decode(der).unwrap();
    // assert_eq!(der, parsed.encode_to_vec().unwrap().as_slice());
    todo!("add DER example from RFC 5753");
}
```

### 3g. Run tests

```bash
cargo test -p synta-certificate
```

## 4. Mark as done

After all tests pass, update `gap-report/missing.json`:
set `"status": "implemented"` on the entry for `CMSECCAlgs-2009-88`.
Record the git commit hash in `"synta_commit"` on the same entry.