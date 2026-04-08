# Task: implement `Lightweight-Directory-Access-Protocol` in synta

**Status:** partial  
**Priority:** 70  
**RFC:** 1777 (`origin/rfc1777.txt`)  
**Area:** applications  
**Target crate:** `synta-new`  

*Some types already implemented in synta source*

## 1. Source

The ASN.1 module is in `origin/rfc1777.txt`.

The `asn1-extractor` agent has not yet run for this RFC. Extract the `Lightweight-Directory-Access-Protocol … DEFINITIONS … BEGIN … END` block from `origin/rfc1777.txt` manually (the module name appears within a few lines of the `DEFINITIONS` keyword).

## 2. IMPORTS

No IMPORTS — this module is self-contained.

## 3. Implementation steps

This module requires a **new crate** `synta-applications` (no existing synta crate covers this area).

### 3a. Scaffold the new crate

```
mkdir -p /path/to/synta/synta-applications/src
mkdir -p /path/to/synta/synta-applications/asn1
```

Model `Cargo.toml` and `build.rs` on `synta-krb5` (the simplest multi-schema crate). Add the new crate to the workspace `members` list in the root `Cargo.toml`.

Then continue with step 3b using the new crate directory.

### 3b. Add the schema and wire code generation

Copy (or symlink) the extracted schema to `synta/asn1/Lightweight-Directory-Access-Protocol.asn1`.

### 3b. Wire code generation in `build.rs`

Open `synta-new/build.rs` and add an entry following the existing pattern:

```rust
println!("cargo:rerun-if-changed={}", asn1_dir.join("Lightweight-Directory-Access-Protocol.asn1").display());
```

Then add the schema to the `schemas` slice:

```rust
("Lightweight-Directory-Access-Protocol.asn1", "lightweight_directory_access_protocol_generated.rs"),
```

### 3c. Include generated types in `lib.rs`

In `synta-new/src/lib.rs` (or the appropriate sub-module), add:

```rust
include!(concat!(env!("OUT_DIR"), "/lightweight_directory_access_protocol_generated.rs"));
```

### 3d. Resolve IMPORT type paths

If the generated code references types from another synta crate, ensure that crate is listed in `Cargo.toml` and that `build.rs` rewrites the imported module name to the correct Rust path (see `imported_type_lifetimes` in `CodeGenConfig`).

### 3e. Build

```bash
cargo build -p synta-new
```

Fix any compilation errors. Common issues:
- Missing lifetime `'a` on borrowed types → add to `imported_type_lifetimes`.
- Unresolved import → verify the FROM module name matches the synta coverage map.

### 3f. Add a roundtrip test

```rust
#[test]
fn roundtrip_lightweight_directory_access_protocol() {
    // Use a DER example from the RFC appendix or construct a minimal valid value.
    // let der: &[u8] = &[/* ... */];
    // let parsed = Lightweight-Directory-Access-Protocol::decode(der).unwrap();
    // assert_eq!(der, parsed.encode_to_vec().unwrap().as_slice());
    todo!("add DER example from RFC 1777");
}
```

### 3g. Run tests

```bash
cargo test -p synta-new
```

## 4. Mark as done

After all tests pass, update `gap-report/missing.json`:
set `"status": "implemented"` on the entry for `Lightweight-Directory-Access-Protocol`.
Record the git commit hash in `"synta_commit"` on the same entry.