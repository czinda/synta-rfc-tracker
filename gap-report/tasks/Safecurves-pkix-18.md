# Task: implement `Safecurves-pkix-18` in synta

**Status:** missing  
**Priority:** 55  
**RFC:** 8410 (`origin/rfc8410.txt`)  
**Area:** security  
**Target crate:** `synta-certificate`  

> **BLOCKED** — implement these missing dependencies first:
> - `AlgorithmInformation-2009`
> - `PKIX1-PSS-OAEP-Algorithms-2009`
> - `CMSAesRsaesOaep-2009`

*Blocked by 3 missing import(s): AlgorithmInformation-2009, PKIX1-PSS-OAEP-Algorithms-2009, CMSAesRsaesOaep-2009; Recent RFC (≥8000)*

## 1. Source

The ASN.1 module is in `origin/rfc8410.txt`.

The `asn1-extractor` agent has not yet run for this RFC. Extract the `Safecurves-pkix-18 … DEFINITIONS … BEGIN … END` block from `origin/rfc8410.txt` manually (the module name appears within a few lines of the `DEFINITIONS` keyword).

## 2. IMPORTS

| Imported types | From module | Synta crate |
|----------------|-------------|-------------|
|  | `AlgorithmInformation-2009` | **MISSING** |
|  | `PKIX1-PSS-OAEP-Algorithms-2009` | **MISSING** |
|  | `CMSAesRsaesOaep-2009` | **MISSING** |

Modules marked **MISSING** must be implemented before this task. Find their task files in `gap-report/tasks/` and complete them first.

## 3. Implementation steps

Add to the **existing** `synta-certificate` crate.

### 3a. Copy the schema

Copy (or symlink) the extracted schema to `synta/asn1/Safecurves-pkix-18.asn1`.

### 3b. Wire code generation in `build.rs`

Open `synta-certificate/build.rs` and add an entry following the existing pattern:

```rust
println!("cargo:rerun-if-changed={}", asn1_dir.join("Safecurves-pkix-18.asn1").display());
```

Then add the schema to the `schemas` slice:

```rust
("Safecurves-pkix-18.asn1", "safecurves_pkix_18_generated.rs"),
```

### 3c. Include generated types in `lib.rs`

In `synta-certificate/src/lib.rs` (or the appropriate sub-module), add:

```rust
include!(concat!(env!("OUT_DIR"), "/safecurves_pkix_18_generated.rs"));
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
fn roundtrip_safecurves_pkix_18() {
    // Use a DER example from the RFC appendix or construct a minimal valid value.
    // let der: &[u8] = &[/* ... */];
    // let parsed = Safecurves-pkix-18::decode(der).unwrap();
    // assert_eq!(der, parsed.encode_to_vec().unwrap().as_slice());
    todo!("add DER example from RFC 8410");
}
```

### 3g. Run tests

```bash
cargo test -p synta-certificate
```

## 4. Mark as done

After all tests pass, update `gap-report/missing.json`:
set `"status": "implemented"` on the entry for `Safecurves-pkix-18`.
Record the git commit hash in `"synta_commit"` on the same entry.