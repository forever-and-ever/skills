# Rust on MAIN

Use the project's existing verifier when available. For ordinary synchronous Rust, start with Verus and its bundled Z3. Check `verus --version` and `rustc --version` in the checkout. The PATH launcher on MAIN applies the house bulk-work policy. Match the Verus release's embedded Rust toolchain to the project's; do not change the default compiler. For a missing version, use the official verus-lang/verus release, verify the platform archive against its published SHA-256, and keep the distribution intact beside other versions.

## A small proof surface

Give a production module the pure decision, not a simplified version of it. Keep I/O outside. Either verify the crate directly or use a small Verus root importing the shipping modules with `#[path]`. Use precisely the production types. The driver may wire imports but must not redefine application semantics. Audit target, features, macros, visibility, overflow and caller preconditions. A proof of a module is not a proof that every caller goes through it.

For plain Rust with no verifier dependency in the production build, register `cfg(verus_keep_ghost)` with Cargo check-cfg. Import `vstd::prelude::*` only under that cfg. Use `#[cfg_attr(verus_keep_ghost, verus_spec(...))]` on functions and loops, `verus_verify` on types, and `#[cfg(verus_keep_ghost)]` for proof items only. Never use the flag to select a different execution path. On releases requiring `proc_macro_hygiene` for loop attributes, the feature belongs only in the Verus root.

```sh
verus --edition=2024 --crate-type=lib --no-cheating --output-json proofs/kernels.rs
```

Keep the exit status, check the whole verification result and require named targets in `func-details`. Verus can succeed on a crate with nothing selected. Review every `requires` against the real caller; a standard-library model may need an explicit premise. Do not paper over unsupported operations with trusted bodies. Narrow the claim or switch technology. The default gate must not download or execute an unpinned verifier.

## When a proof stalls

- Separate a front-end limitation from a failed obligation. Reduce the unsupported construct to one function before adding solver hints. On the pinned 2026-11-02 release, a call in a match guard could fail in the verifier front end; moving the call into the arm exposed the actual obligation. A temporary empty state plus `std::mem::swap` can express taking a linear payload with a modeled library operation. Never replace a missing model with a trusted assertion.
- Keep layout and time units explicit at the adapter. Give the verifier the unsimplified upper bound *before* narrowing. Establish product bounds, quotient and remainder identities locally before trying to prove a nonlinear loop invariant.
- For a loop with a `break`, Verus checks an ordinary invariant at that exit too. Moving the exit condition to the loop guard can make the termination and result facts coincide. A quantified fact hidden under another quantifier may need a named predicate and a trigger on the actual indexed element.
- Generic callbacks need real premises: total on the visited inputs and, if reused as a mathematical relation, a unique result there. State those premises and check the actual closure separately. A proof about every conforming projection does not prove an arbitrary closure conforms.

A working example on MAIN: `~/programming/projects/codex-1337/proofs`. The project's `just verify` checks the same files that Cargo consumes. The proof root, release pin and module contracts live with the project.
