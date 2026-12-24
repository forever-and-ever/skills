---
name: rust-bootstrap
description: "Bootstrap a Rust workspace, retrofit manifest-owned lint and verification policy, or review the house template during a fleet compiler rollout."
---

# Rust Bootstrap

[assets/template](assets/template) is the house Rust starter. Read `$style-doctrine` and its Rust addendum for policy, `$fleet-doctrine` for compiler ownership and maintenance scope, and `$crate-structure` for workspace boundaries. Apply `$dependency-hygiene` before adding dependencies.

## Compiler

Identify the owner before running Cargo. Foundry products and workspaces under an enclosing toolchain inherit their compiler. Copy [the standalone selector](assets/standalone/rust-toolchain.toml) only for an independent project that chooses rustup's `stable` channel. Preserve explicit release and proof pins. Check `rustc --version` and `cargo --version` in the destination.

Set `rust-version` only for a minimum supported Rust version the project commits to testing. Never infer it from the build host.

Before a compiler rollout, run `RUSTUP_TOOLCHAIN="$channel" ./assets/template/check.py verify` from this skill with the candidate channel. After promotion, compare the effective compiler in each inheriting checkout with its owner.

## Target state

- The root `Cargo.toml` owns all lint levels in `[workspace.lints.rust]`, `[workspace.lints.rustdoc]`, and `[workspace.lints.clippy]`, including `warnings = "deny"`. Every member crate declares `[lints] workspace = true`. Cargo's own `[lints.cargo]` namespace is unstable and unused; Clippy's `cargo` group is unrelated.
- Clippy's `all`, `pedantic`, and `cargo` groups are denied. `restriction` lints are enabled individually, because the group is self-contradictory; `nursery` stays off, because it is unstable.
- The template's house exceptions are present and inherit their rationale from the template. Every project-specific exception has a concrete reason beside it; one comment may cover a coherent group. Local suppressions use `#[expect(..., reason = "...")]`, or `#[allow(..., reason = "...")]` when stable.
- Internal tools allow `missing_docs`, `missing_errors_doc`, and `missing_panics_doc`; a library keeps them when its API documentation is part of the product.
- `unsafe_code` is denied. A project that needs `unsafe` instead denies `unsafe_op_in_unsafe_fn` and `undocumented_unsafe_blocks`.
- `clippy.toml` holds only configuration knobs, such as allowing `expect`, `unwrap`, and `panic` in tests, or is absent. Its lookup is unstable, so it never holds allow or deny policy.
- `[workspace.metadata.rust-starter]` holds the format, Clippy, test, and doc command vectors and an ordered `canonicalize_commands` pipeline. Clippy covers every workspace member and supported target. For incompatible features, replace `--all-features` with the supported combinations.
- `[workspace.metadata.rust-starter.source_files]` sets `max_lines` deliberately, 3000 by default, with explicit `exclude` patterns for checked-in generated code. Clippy's `too_many_lines` measures functions and is a house exception; this cap measures files.
- `check.py`, or another runner that stays equally thin, executes that metadata: `check` enforces the file cap, canonicalizes, then verifies formatting, lints, and tests; `verify` skips canonicalization and uses the committed lockfile without rewriting it; `deep` adds docs; `fix` only canonicalizes. No runner, CI file, or editor configuration restates lint flags.
- No committed file, runner, CI job, or command vector sets a Cargo target directory. Artifact placement belongs to the operator's ambient configuration; CI may set `CARGO_TARGET_DIR` ephemerally.
- `AGENTS.md` follows `$agents-md-style` and names the gate.
- Every OS resource the product acquires has an RAII owner, per the Rust addendum.
- The template-only `cargo_common_metadata` exception is removed once package metadata is filled in, or replaced with the project's own reason.

## Fresh repository

For a new member of an existing workspace, inherit its policy instead of nesting a second starter. For an independent repository:

1. Initialize Git if the target is empty and outside any worktree.
2. Copy the template including dotfiles, excluding caches. Set package names, members, license and publication policy. Merge the `AGENTS.md` charter with local instructions.
3. Review test allowances, documentation and `unsafe` policy, file limits, resource ownership and feature combinations. Preserve stronger requirements.
4. Run `./check.py check`, review the resulting lockfile, then run `./check.py verify`. Run doctests separately for libraries.
5. For a new project under the programming root, record its agreed tier in `catalogue.toml`, run `project --index` and check `project --tier NAME`.

## Existing repository

A retrofit ratchets a living repository toward the target state; it never pastes the template over it.

First inventory every place policy may live: root and member manifests, `.cargo/config.toml` and runner `--target-dir` flags, `AGENTS.md` files, runners (`check.py`, `xtask`, `justfile`, shell scripts), CI, canonicalization commands, `clippy.toml`, `rust-toolchain.toml`, editor settings, the active toolchain versions, and oversized source files and checked-in generated code. Establish what policy exists and where it is duplicated.

Keep every local rule stricter than the template: extra bans, stricter rustdoc policy, deeper gates, tighter `unsafe` policy, a lower file cap. Keep exceptions with a real local reason, moving repo-wide ones into the root manifest. Remove an exception inherited from an old shared profile when force-enabling the lint shows that no stronger concern remains. Where a repository diverges deliberately, adapt the pattern instead of forcing uniformity.

Then tighten in this order:

1. Bring `AGENTS.md` to `$agents-md-style`: name the gate, keep local rules, and drop doctrine restatements.
2. Check local and CI compiler selection against the owner. A retrofit does not authorize a compiler upgrade.
3. Remove committed target-directory settings and runner flags; keep unrelated portable Cargo configuration, and never edit user-global configuration.
4. Install the workspace lint tables.
5. Add `[lints] workspace = true` to every member crate.
6. Move lint flags from scripts, CI, and `clippy.toml` into the manifest, deleting each copy only after the manifest owns the equivalent policy and the effective gate is unchanged. `-D warnings` becomes `warnings = "deny"`.
7. Put a reason on every local suppression.
8. Reduce the runner to orchestration, moving any existing auto-fix pass into `canonicalize_commands`.
9. Install the file cap, keeping a stricter existing one. Split, explicitly exclude, or accept under a tighter local rule each file already over the cap; do not raise the cap to fit it.
10. Add the deep gate if the repository can sustain it.

A global `expect_used = "allow"` usually serves tests: replace it with `expect_used = "deny"` and `allow-expect-in-tests = true` in `clippy.toml`. Domain-heavy code such as geometry, parsing, or numerics may keep justified exceptions; the goal is explicit, centralized exceptions, not zero. CI calls the runner or the manifest commands, using `verify` when it must detect drift without rewriting files.

## Deep gate

For a mature repository, add:

- `cargo hack clippy --workspace --all-targets --feature-powerset` and `cargo hack test --workspace --feature-powerset`, degrading to `--each-feature` or grouped subsets if the powerset explodes
- `cargo doc --workspace --all-features --no-deps`
- `cargo deny check`
- `cargo nextest`, with doctests run separately, and `cargo semver-checks` for published libraries

Declare custom cfgs through `unexpected_cfgs` with `check-cfg`, so that misspelled cfg names fail. Point rust-analyzer's check command at Clippy with all targets and features, so that editor diagnostics match the gate. A scheduled, non-blocking CI job after toolchain updates surfaces new Clippy lints early.
