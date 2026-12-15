# Rust on MAIN

Use [upstream Verus](https://github.com/verus-lang/verus) with its unmodified matching vstd and Z3. Use the PATH launcher on MAIN. Check `verus --version --output-json` and `rustc -Vv` in the checkout. Pin a reviewed clean upstream revision in the gate. Reject a missing verifier, dirty build, wrong revision or incompatible Rust toolchain. Pin any [companion library](https://github.com/forever-and-ever/verus-1337) separately; include its proof sources under the same untrusted root.

The Foundry fleet compiler and the workstation rustup default advance together. Inherit that clock unless a project has its own compiler constraint. Cargo's `rust-version` is a compatibility floor, not a compiler selector. A coordinated bump checks the verifier, CI and installed targets; an individual proof must not change the machine default.

## A small proof surface

Give a production module the pure decision, not a simplified version of it. Keep I/O outside. Either verify the crate directly or use a small Verus root importing the shipping modules with `#[path]`. Use precisely the production types. The driver may wire imports but must not redefine application semantics. Audit target, features, macros, visibility, overflow and caller preconditions. A proof of a module is not a proof that every caller goes through it.

For plain Rust with no verifier dependency in the production build, register `cfg(verus_keep_ghost)` with Cargo check-cfg. Import `vstd::prelude::*` only under that cfg. Use `#[cfg_attr(verus_keep_ghost, verus_spec(...))]` on functions and loops, `verus_verify` on types, and `#[cfg(verus_keep_ghost)]` for proof items only. Never use the flag to select a different execution path. On releases requiring `proc_macro_hygiene` for loop attributes, the feature belongs only in the Verus root.

For example, from the root of the [companion](https://github.com/forever-and-ever/verus-1337), check the map lemmas and their round trip:

```sh
verus --edition=2024 --crate-type=lib --no-cheating --output-json support/proof.rs
```

Mark the root with `#![verus::untrusted]`. Label decisive postconditions with `#![verifier::proof_note("…")]`. Require a successful exit, whole-crate verification and the expected labelled obligations in `func-details`. Review formula changes even when the labels match. Verus can succeed on a crate with nothing selected. Review every `requires` against the real caller; a standard-library model may need an explicit premise. Do not paper over unsupported operations with trusted bodies. Find a supported representation or another verification method; report any gap. The default gate must not download or execute an unpinned verifier.

Compare verifier dependencies with the production build and reject alternate executable paths under ghost configuration. Source inclusion alone does not prove caller reachability, equivalence after erasure or cleanup on cancellation. Exercise those boundaries independently. Audit trusted library specifications separately from client proofs.

## Temporal algebra

For a progress obligation that survives a [counterexample search](refinement.md#challenge-progress), [the temporal algebra](https://github.com/forever-and-ever/verus-1337/tree/main/temporal) can prove `P leads_to Q` from production transition contracts. Derive enabledness from the pre-state, independently of the outcome. A postcondition constrains returning calls; it cannot supply the next event or rule out divergence.

The Rust explorer searches bounded schedules. Replay a candidate cycle and check that the state closes, the same obligation remains outstanding and the fairness clauses hold. A certified infinite counterexample refutes the claim for the specified relation. Establish reachability in the driver separately.

## When a proof stalls

- Separate a front-end limitation from a failed obligation. Reduce the unsupported construct to one function before adding solver hints. Moving a call from a match guard into the arm can expose the actual obligation. A temporary empty state plus `std::mem::swap` can express taking a linear payload with a modeled library operation. Never replace a missing model with a trusted assertion.
- Keep layout and time units explicit at the adapter. Give the verifier the unsimplified upper bound *before* narrowing. Establish product bounds, quotient and remainder identities locally before trying to prove a nonlinear loop invariant.
- For a loop with a `break`, Verus checks an ordinary invariant at that exit too. Moving the exit condition to the loop guard can make the termination and result facts coincide. A quantified fact hidden under another quantifier may need a named predicate and a trigger on the actual indexed element.
- Generic callbacks need real premises: total on the visited inputs and, if reused as a mathematical relation, a unique result there. State those premises and check the actual closure separately. A proof about every conforming projection does not prove an arbitrary closure conforms.

A working example on MAIN: `~/programming/projects/codex-1337/proofs`. The project's `just verify` checks the same files that Cargo consumes. The proof root, release pin and module contracts live with the project.
