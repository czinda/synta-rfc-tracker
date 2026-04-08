# Task: implement `KerberosV5AuthenticationIndicators` in synta

**Status:** missing  
**Priority:** 90  
**RFC:** 8129 (`origin/rfc8129.txt`)  
**Area:** security  
**Target crate:** `synta-krb5`  

*Recent RFC (≥8000)*

## 1. Source

The ASN.1 module is in `origin/rfc8129.txt`.

The `asn1-extractor` agent has not yet run for this RFC. Extract the `KerberosV5AuthenticationIndicators … DEFINITIONS … BEGIN … END` block from `origin/rfc8129.txt` manually (the module name appears within a few lines of the `DEFINITIONS` keyword).

## 2. IMPORTS

No IMPORTS — this module is self-contained.

## 3. Implementation steps

Add to the **existing** `synta-krb5` crate.

### 3a. Copy the schema

Copy (or symlink) the extracted schema to `synta/asn1/KerberosV5AuthenticationIndicators.asn1`.

### 3b. Wire code generation in `build.rs`

Open `synta-krb5/build.rs` and add an entry following the existing pattern:

```rust
println!("cargo:rerun-if-changed={}", asn1_dir.join("KerberosV5AuthenticationIndicators.asn1").display());
```

Then add the schema to the `schemas` slice:

```rust
("KerberosV5AuthenticationIndicators.asn1", "kerberos_v5authentication_indicators_generated.rs"),
```

### 3c. Include generated types in `lib.rs`

In `synta-krb5/src/lib.rs` (or the appropriate sub-module), add:

```rust
include!(concat!(env!("OUT_DIR"), "/kerberos_v5authentication_indicators_generated.rs"));
```

### 3d. Resolve IMPORT type paths

If the generated code references types from another synta crate, ensure that crate is listed in `Cargo.toml` and that `build.rs` rewrites the imported module name to the correct Rust path (see `imported_type_lifetimes` in `CodeGenConfig`).

### 3e. Build

```bash
cargo build -p synta-krb5
```

Fix any compilation errors. Common issues:
- Missing lifetime `'a` on borrowed types → add to `imported_type_lifetimes`.
- Unresolved import → verify the FROM module name matches the synta coverage map.

### 3f. Add a roundtrip test

```rust
#[test]
fn roundtrip_kerberos_v5authentication_indicators() {
    // Use a DER example from the RFC appendix or construct a minimal valid value.
    // let der: &[u8] = &[/* ... */];
    // let parsed = KerberosV5AuthenticationIndicators::decode(der).unwrap();
    // assert_eq!(der, parsed.encode_to_vec().unwrap().as_slice());
    todo!("add DER example from RFC 8129");
}
```

### 3g. Run tests

```bash
cargo test -p synta-krb5
```

## 4. Mark as done

After all tests pass, update `gap-report/missing.json`:
set `"status": "implemented"` on the entry for `KerberosV5AuthenticationIndicators`.
Record the git commit hash in `"synta_commit"` on the same entry.