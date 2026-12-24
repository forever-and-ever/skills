---
name: crate-structure
description: "Design and review Rust crate boundaries, workspace partitions, feature graphs and build latency. Use for substantive Rust changes, new workspaces, dependency changes, splits and merges, compile-time regressions, and proactive graph hygiene."
---

# Crate Structure

Optimize the edit → verified result loop without weakening behavior, supported builds or release independence. Neither crate count nor source length is the objective.

## Before changing a boundary

Name the product, common edit and narrowest gate that catches a wrong result. Weight edit paths by their observed frequency. Optimize a clean release build separately from the inner loop. Trace the touched crate's inputs and reverse consumers. Even on feature work, look for one unnecessary dependency or misplaced responsibility on that path. Use `$dependency-hygiene` for the keep, trim or replace decision. Do not broaden a review into an unsolicited rewrite.

From a trusted workspace, run [scripts/cuts.py](scripts/cuts.py) with Cargo on PATH. For example:

```sh
cuts="${CODEX_HOME:-$HOME/.codex}/skills/crate-structure/scripts/cuts.py"
"$cuts"
"$cuts" -p "$package" --target "$target"
"$cuts" -p "$package" --target "$target" --dev --json
```

Match the actual build with `--no-default-features` and `-F` where needed. The default is a joint workspace resolution of normal and build edges for the host. Repeat with `-p` to resolve one package separately: workspace feature unification can radically change the answer. `--dev` includes test edges. Keep JSON local; it contains source paths. A frozen resolution failure means missing coverage, not an empty graph. Inspect the lockfile and cache; do not unlock the workspace to complete a scan.

- **Exclusive / branch:** how many package identities this consumer reaches only through one direct dependency, versus all identities below that edge including itself. Multiple paths through one first hop count once. Cutting two edges together can release shared work neither owns alone.
- **Reverse roots:** other selected roots reaching a member, directly or transitively. Combine this with edit frequency to find expensive boundaries. One isolated package cannot establish workspace fan-out.
- The report groups Cargo's displayed package identities, traverses feature variants and merges aliases of the same dependency. Host and target units with identical labels can coalesce. This is a fixed-graph estimate, not a count of compiler jobs or time saved. Confirm causes with `cargo tree -e features -i NAME` and `cargo tree -d` under the same selection. Re-resolve after the edit.

## Choose a cut

- Keep decisions and invariants in a core with no incidental UI, transport, persistence, executor or platform dependencies. Wire concrete adapters at the outside. Move an edge to its real consumer before creating another crate.
- Start with private modules. Split when a named boundary enforces a one-way dependency, isolates substantial build work, enables independent tests or serves distinct products. State which consumer stops rebuilding or which illegal dependency becomes impossible. Merge crates that only forward calls, always change together or serialize the critical path without buying isolation.
- Keep high-fan-out APIs small and stable. Avoid leaking volatile implementation types, generics and derives into every consumer. Share a contract only when its semantics are shared. Keep fixtures, test harnesses, optional backends and build tools off production paths.
- Inspect default features and feature unions. A workspace dependency's enabled features are additive. Isolate platform edges with target conditions. Keep proc macros and build scripts narrow; bound generation inputs, declare rerun triggers and avoid rewriting identical outputs. Do not trade compile cost for runtime regressions without evidence.
- Respect the project's membership, dependency direction and release gates. A common policy does not require a common Cargo workspace or lockfile. For Poolrooms use its line and cell-wall checks; distinguish local overrides from registry-resolved release builds.

## Prove the result

Compare the same roots, targets, feature sets and gate before and after. Check the focused consumer, affected reverse consumers and integrated workspace. Test the feature combinations and package forms actually promised. For a durable forbidden edge, prefer an existing mechanical gate to prose.

For build-speed claims use `$affinity-doctrine` and its measurement lane. Hold compiler, profile, workers, target, dependency sources and cache policy fixed. Compare clean build, no-op, representative leaf edit and shared API edit separately. Inspect Cargo timings, critical path, rebuilt units and link work. Repeat matched measurements; report wall time and spread. Never erase a shared cache for a cold trial. Without timings, report graph changes only.
