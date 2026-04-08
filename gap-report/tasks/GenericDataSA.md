# Task: implement `GenericDataSA` in synta

**Status:** missing  
**Priority:** 30  
**RFC:** 4534 (`origin/rfc4534.txt`)  
**Area:** uncategorized  
**Target crate:** `synta-certificate`  

> **BLOCKED** — implement these missing dependencies first:
> - `PolicyToken`

*Blocked by 1 missing import(s): PolicyToken*

## 1. Source

The ASN.1 module is in `origin/rfc4534.txt`.

The `asn1-extractor` agent has not yet run for this RFC. Extract the `GenericDataSA … DEFINITIONS … BEGIN … END` block from `origin/rfc4534.txt` manually (the module name appears within a few lines of the `DEFINITIONS` keyword).

## 2. IMPORTS

| Imported types | From module | Synta crate |
|----------------|-------------|-------------|
|  | `PKIX1Implicit88` | `synta-certificate` *(via alias → `X509-Certificate`)* |
|  | `PolicyToken` | **MISSING** |

Modules marked **MISSING** must be implemented before this task. Find their task files in `gap-report/tasks/` and complete them first.

## 3. Implementation steps

Add to the **existing** `synta-certificate` crate.

### 3a. Copy the schema

Copy (or symlink) the extracted schema to `synta/asn1/GenericDataSA.asn1`.

### 3b. Wire code generation in `build.rs`

Open `synta-certificate/build.rs` and add an entry following the existing pattern:

```rust
println!("cargo:rerun-if-changed={}", asn1_dir.join("GenericDataSA.asn1").display());
```

Then add the schema to the `schemas` slice:

```rust
("GenericDataSA.asn1", "generic_data_sa_generated.rs"),
```

### 3c. Include generated types in `lib.rs`

In `synta-certificate/src/lib.rs` (or the appropriate sub-module), add:

```rust
include!(concat!(env!("OUT_DIR"), "/generic_data_sa_generated.rs"));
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
fn roundtrip_generic_data_sa() {
    // Use a DER example from the RFC appendix or construct a minimal valid value.
    // let der: &[u8] = &[/* ... */];
    // let parsed = GenericDataSA::decode(der).unwrap();
    // assert_eq!(der, parsed.encode_to_vec().unwrap().as_slice());
    todo!("add DER example from RFC 4534");
}
```

### 3g. Run tests

```bash
cargo test -p synta-certificate
```

## 4. Mark as done

After all tests pass, update `gap-report/missing.json`:
set `"status": "implemented"` on the entry for `GenericDataSA`.
Record the git commit hash in `"synta_commit"` on the same entry.