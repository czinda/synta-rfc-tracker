# Task: implement `GostR3410-EncryptionSyntax` in synta

**Status:** partial  
**Priority:** 35  
**RFC:** 4490 (`origin/rfc4490.txt`)  
**Area:** applications  
**Target crate:** `synta-certificate`  

> **BLOCKED** — implement these missing dependencies first:
> - `Cryptographic-Gost-Useful-Definitions`
> - `GostR3410-94-PKISyntax`
> - `GostR3410-2001-PKISyntax`
> - `Gost28147-89-EncryptionSyntax`

*Some types already implemented in synta source; Blocked by 4 missing import(s): Cryptographic-Gost-Useful-Definitions, GostR3410-94-PKISyntax, GostR3410-2001-PKISyntax…*

## 1. Source

The ASN.1 module is in `origin/rfc4490.txt`.

The `asn1-extractor` agent has not yet run for this RFC. Extract the `GostR3410-EncryptionSyntax … DEFINITIONS … BEGIN … END` block from `origin/rfc4490.txt` manually (the module name appears within a few lines of the `DEFINITIONS` keyword).

## 2. IMPORTS

| Imported types | From module | Synta crate |
|----------------|-------------|-------------|
|  | `PKIX1Explicit88` | `synta-certificate` *(via alias → `X509-Certificate`)* |
|  | `Cryptographic-Gost-Useful-Definitions` | **MISSING** |
|  | `GostR3410-94-PKISyntax` | **MISSING** |
|  | `GostR3410-2001-PKISyntax` | **MISSING** |
|  | `Gost28147-89-EncryptionSyntax` | **MISSING** |

Modules marked **MISSING** must be implemented before this task. Find their task files in `gap-report/tasks/` and complete them first.

## 3. Implementation steps

Add to the **existing** `synta-certificate` crate.

### 3a. Copy the schema

Copy (or symlink) the extracted schema to `synta/asn1/GostR3410-EncryptionSyntax.asn1`.

### 3b. Wire code generation in `build.rs`

Open `synta-certificate/build.rs` and add an entry following the existing pattern:

```rust
println!("cargo:rerun-if-changed={}", asn1_dir.join("GostR3410-EncryptionSyntax.asn1").display());
```

Then add the schema to the `schemas` slice:

```rust
("GostR3410-EncryptionSyntax.asn1", "gost_r3410_encryption_syntax_generated.rs"),
```

### 3c. Include generated types in `lib.rs`

In `synta-certificate/src/lib.rs` (or the appropriate sub-module), add:

```rust
include!(concat!(env!("OUT_DIR"), "/gost_r3410_encryption_syntax_generated.rs"));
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
fn roundtrip_gost_r3410_encryption_syntax() {
    // Use a DER example from the RFC appendix or construct a minimal valid value.
    // let der: &[u8] = &[/* ... */];
    // let parsed = GostR3410-EncryptionSyntax::decode(der).unwrap();
    // assert_eq!(der, parsed.encode_to_vec().unwrap().as_slice());
    todo!("add DER example from RFC 4490");
}
```

### 3g. Run tests

```bash
cargo test -p synta-certificate
```

## 4. Mark as done

After all tests pass, update `gap-report/missing.json`:
set `"status": "implemented"` on the entry for `GostR3410-EncryptionSyntax`.
Record the git commit hash in `"synta_commit"` on the same entry.