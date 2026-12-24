---
name: fleet-doctrine
description: "Choose maintenance scope and compiler authority across the programming fleet. Use for all-project sweeps, recurring scans, toolchain rollouts, fleet tooling, Rust bootstrap reviews, and suspending, resuming or archiving projects."
---

# Fleet Doctrine

## Membership

The programming catalogue owns maintenance status. “Everything”, “all projects”, “living” and unattended jobs mean **active only**. Start with `project --list`, one path per line. Require success before consuming the list. Intersect it with the task's language, ownership and release boundaries.

A listed directory is not permission to walk every descendant. Stop at nested project boundaries, even inside active umbrellas. Process each selected checkout and workspace once; a catalogue entry can be a member rather than a repository. Keep upstream code, vendored trees, generated files and linked worktrees out of discovery. Never replace a failed inventory with a recursive scan.

`project NAME` locates any entry. `project --tier NAME` reports its tier. To review membership use `project --list suspended` or `project --list archived`. An inventory, an open checkout, recent activity or a dependency from an active project does not change status.

A migration report, review bundle or handoff is not a project. Keep durable evidence with its owner and disposable material in a temporary directory. On closeout remove scratch, merged worktrees and their build outputs. Flag orphaned records for disposition rather than enrolling them in the fleet.

## Transitions

Each catalogue path appears once in `catalogue.toml` under the programming root. Make transitions only on the owner's direction.

- **Active:** eligible for routine maintenance, audits, compiler rolls and shared build policy.
- **Suspended:** keep the checkout and its state in place. Skip automatic maintenance and scans. An explicit task can address it without resuming it. To pause or resume, move its entry between `[active]` and `[suspended]`.
- **Archived:** keep under `archived/` in `[archived]`. No maintenance until explicitly unarchived. Before moving, verify a recoverable backup, release live users and check linked worktrees, services and consumers. Prune only proven reproducible environments, caches and build outputs. Preserve source, local edits, lockfiles, inputs, evidence and irreplaceable artifacts. Do not leave compatibility links.

After a transition run `project --index` and check both the explicit lookup and the default list. Recheck membership before landing a long sweep. Record skipped work separately from failures.

## Compiler ownership

Find the compiler owner before changing versions. For Foundry consumers, inspect `$(project eternalist_foundry)/rust-toolchain.toml` and the green `fleet` workflow revision. Poolrooms inherits that pin; verify its cell walls. Change the owner once rather than scattering copies. Outside that line, respect independent pins, upstream requirements and proof toolchains. A manifest's `rust-version` is a compatibility promise, not a compiler selector.

## Rust baseline

`$rust-bootstrap` owns the sole starter. On a compiler rollout, test its unmodified template under the proposed compiler before promotion. For each active first-party workspace in scope, compare compiler ownership, lint inheritance, locked verification and feature coverage against that baseline. Keep stronger local rules and justified exceptions. Report drift separately from build failures; fix shared defects in the template before propagating them.

Use `$affinity-doctrine` and the PATH wrappers; leave target directories to them. For dependency changes use `$dependency-hygiene` and `$crate-structure`. Keep each repository's gate, release and installation independent. Before pushing, inspect the entire outgoing range. Never bundle unrelated experiments into a fleet rollout.
