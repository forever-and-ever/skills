---
name: dependency-hygiene
description: "Evaluate dependencies before adding, widening, upgrading or replacing them, and find existing imports worth cutting. Use for dependency reviews, manifest and lockfile changes, build and runtime dependencies, and in-house versus third-party decisions in any language."
---

# Dependency Hygiene

An **underwater dependency** costs more to keep than the cheapest alternative that preserves the consumer's promises. Judge a use, not a package name. Owning a sliver of behavior can be cheap. Owning the specification behind it can be ruinous.

## Admission

Before importing a capability, name the observable behavior, including errors, accepted inputs, portability and compatibility. Look for it in the standard library, the existing graph and a narrower configuration. Compare those with a small local implementation and the proposed dependency. Prefer the smallest total obligation, including verification, upgrades and incident response.

On substantive changes, check the highest-cost relevant edge even when its manifest line is unchanged. Review new transitives on lockfile-only changes. Bound routine review to the affected path. A review request authorizes findings, not edits.

## Triage

Score the direct **consumer → dependency** edge for the actual release target and feature set. Assess build, test and optional configurations separately. Record the reason for a surprising dependency or exception beside the owning declaration. Remove the exception when its premise expires. Use the smallest applicable ownership class:

| Class | What replacing the used surface would require |
|---|---|
| 0 · redundant | No new behavior: unused, already supplied, or removable configuration |
| 1 · bounded | A closed local rule with an independent oracle and no evolving external contract |
| 2 · substantial | A maintained algorithm, interoperability suite, platform matrix or public type migration |
| 3 · specialist | Ongoing expert assurance, adversarial input safety or ecosystem-wide compatibility |

Rank within a class by the sum of these review signals. The bands prioritize investigation; they do not establish savings.

| Signal | 0 | 1 | 2 |
|---|---|---|---|
| Exclusive packages including the dependency | 0–2 | 3–19 | 20+ |
| Maintenance | Positive evidence of support or completed scope with verified compatibility | Concrete unresolved compatibility or maintenance failure | Explicit abandonment, archived upstream without a successor, or unmaintained advisory |
| Build and deployment | No new execution boundary | Adds build-time execution, such as a proc macro or install hook | Adds a native toolchain, runtime service or platform-specific binary |

Count each signal once, at its highest applicable level. Mark unavailable evidence `?` and report a range, not a guessed zero. Date maintenance evidence. A quiet release history, low downloads or a `0.x` version alone prove nothing. Check the upstream's response to a real issue, support for current targets and the availability of fixes.

Measure exclusive packages by removing one direct edge from the resolved graph and counting packages no longer reachable from that consumer. Do not charge a shared subtree to every parent. In Rust use `$crate-structure`. For other ecosystems compare native locked resolutions with the same markers, extras and environment. A zero count can still hide costly feature activation or an exposed API type.

## Disposition

- **Class 0:** remove after checking generated code, dynamic loading, build hooks and other supported configurations.
- **Class 1:** trial a cut first when the known score reaches 2, or measurements show material cost. Compare the complete local obligation, not merely implementation lines.
- **Classes 2–3:** first trim features, narrow scope, consolidate versions, isolate adapters or switch to a maintained implementation. A high score does not justify rebuilding a parser, serialization ecosystem or security primitive. `serde` for interchange and `syn` for Rust syntax usually earn their place. Neither gets a blanket exemption.
- **Policy violations** such as a prohibited license, untrusted source or actionable security advisory take the project's mandatory path regardless of score. Keep existing security checks.

Re-resolve a proposed change and compare actual additions, removals and feature changes. Exercise the promised behavior against the old implementation or independent fixtures, including failure cases. Check supported targets, public consumers and packaging. A count reduction cannot pay for a broken contract. Prefer a local module until multiple independent consumers demonstrably share the same invariant.

For a sweep, start with an explicit roster of maintained products. Rank repeated uses across products without summing overlapping closures. Group fixes at their common owner. Report `consumer → edge | use | ownership | cost evidence | action | proof or blocker`. For routine work, surface only a material choice, change or unresolved risk.
