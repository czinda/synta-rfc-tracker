# Task: implement `PrivateKeyPossessionStatement-2025` in synta

**Status:** missing  
**Priority:** 90  
**RFC:** 9883 (`origin/rfc9883.txt`)  
**Area:** security  
**Target crate:** `synta-certificate`  

*Recent RFC (≥8000)*

## 1. Source

The ASN.1 module is in `origin/rfc9883.txt`.

The `asn1-extractor` agent has not yet run for this RFC. Extract the `PrivateKeyPossessionStatement-2025 … DEFINITIONS … BEGIN … END` block from `origin/rfc9883.txt` manually (the module name appears within a few lines of the `DEFINITIONS` keyword).

## 2. IMPORTS

| Imported types | From module | Synta crate |
|----------------|-------------|-------------|
|  | `PKIX-CommonTypes-2009` | `synta-certificate` |
|  | `PKIX1Explicit-2009` | `synta-certificate` |
|  | `CryptographicMessageSyntax-2010` | `synta-certificate` |

## 3. Implementation steps

Add to the **existing** `synta-certificate` crate.

### 3a. Copy the schema

Copy (or symlink) the extracted schema to `synta/asn1/PrivateKeyPossessionStatement-2025.asn1`.

### 3b. Wire code generation in `build.rs`

Open `synta-certificate/build.rs` and add an entry following the existing pattern:

```rust
println!("cargo:rerun-if-changed={}", asn1_dir.join("PrivateKeyPossessionStatement-2025.asn1").display());
```

Then add the schema to the `schemas` slice:

```rust
("PrivateKeyPossessionStatement-2025.asn1", "private_key_possession_statement_2025_generated.rs"),
```

### 3c. Include generated types in `lib.rs`

In `synta-certificate/src/lib.rs` (or the appropriate sub-module), add:

```rust
include!(concat!(env!("OUT_DIR"), "/private_key_possession_statement_2025_generated.rs"));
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
fn roundtrip_private_key_possession_statement_2025() {
    // Use a DER example from the RFC appendix or construct a minimal valid value.
    // let der: &[u8] = &[/* ... */];
    // let parsed = PrivateKeyPossessionStatement-2025::decode(der).unwrap();
    // assert_eq!(der, parsed.encode_to_vec().unwrap().as_slice());
    todo!("add DER example from RFC 9883");
}
```

### 3g. Run tests

```bash
cargo test -p synta-certificate
```

## 4. Mark as done

After all tests pass, update `gap-report/missing.json`:
set `"status": "implemented"` on the entry for `PrivateKeyPossessionStatement-2025`.
Record the git commit hash in `"synta_commit"` on the same entry.