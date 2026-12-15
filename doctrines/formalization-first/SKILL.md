---
name: formalization-first
description: Derive mathematical semantics before code and verify the implementation. Use for semantics.md, verified project setup and changes to specifications, proofs or consequential behavior, including reviews and optimization. Skip unrelated prose and cosmetic edits.
---

# Formalization first

**Derive the mathematical semantics first.** State what must hold independently of how to compute it. Design from the observable promise down to the representation. Justify it from the implementation back up. For a local change this may take one sentence.

## Authority

Human intent governs the semantics. In every formally verified project maintain `semantics.md` at the repository root. For the claims it makes, it is the sole authority on correctness. It may explicitly incorporate named chapters. State each law once. Machine specifications translate the law; proofs and observations supply evidence. Presume a conflicting implementation, contract or proof wrong even if every check passes.

Name the domain, observations, legal histories, laws, policy choices and environmental assumptions as needed. Distinguish a deliberate freedom from a question not yet modeled. Silence does not authorize changing behavior. A law covers every way of violating it, even through an unmodeled component. Keep proof coverage separate from the scope of the law.

On adoption, reconcile existing promises rather than canonizing whatever the code does. Add this invariant to the project's root `AGENTS.md` under `$agents-md-style` and require a nonempty root document in the ordinary verification gate:

- Under formalization: `semantics.md` alone defines correctness within its scope; presume conflicting code or proofs wrong

## Derive the program

**Feature order:** intent → proposed laws in `semantics.md` → abstract proofs → machine contracts → implementation → refinement proofs. Keep proposals separate from accepted laws until authorized.

1. **Find the ontology.** If the code vanished, what objects, relations, operations and observers would remain? Two histories can look identical now yet permit different next actions. Merge them only if no permitted continuation can distinguish them.
2. **Build the theory.** Start with the smallest shared vocabulary and its laws. Construct richer objects from simpler ones. Prove a shared law once and show that each interpretation satisfies its premises. Unify by meaning, not by data layout.
3. **Prove the design before choosing a representation.** Construct an abstract implementation or a strategy that satisfies the laws together. One legal example shows possibility for that case, not that every allowed request has a legal response. Try to force a contradiction, an impossible demand or a result the user would reject. If one appears, show the counterexample or impossibility argument, propose a correction and seek a decision. Never implement a known mistake just because the math is consistent.
4. **Derive the obligations.** Decompose the promise into local guarantees and show why they suffice together. Include failure, interference and progress where relevant. Check whether the specification permits refusing every request. At each handoff identify who supplies each premise, how the transfer preserves it and what remains assumed. A law for every limit does not establish which limit the caller supplies.
5. **Choose the representation.** Prefer types and constructors that enforce the laws on every path. Bind authority to the exact operands, scope and lifetime. Make a one-shot effect consume its authorization. Check deserialization, cancellation, stale work and alternate entry points. Within scope, replace any design that fights the theory. Preserve the promises, resource limits and evidence that could refute the replacement.

Translate the accepted laws into machine contracts and a check that distinguishes the intended behavior. Implement and discharge the refinement obligations. New discoveries can send the work back up this chain. Narrowing the domain, strengthening an assumption or removing an observation can weaken a promise. Such changes need authorization just as changing a conclusion does. Bug fixes, refactors and optimizations normally preserve the laws unchanged.

On a fresh project follow one consequential promise through the entire path to its observable effect. For interacting components or progress claims, read [compositional refinement](references/refinement.md).

## Choose the evidence

Before a substantial proof, ask:

- What plausible mistake must the law reject?
- What materially different correct implementation must it permit?
- What consequential failure could still pass, and what would detect it?

Choose the least costly evidence that meets the required level of assurance. Mechanize a law when it adds substantial assurance beyond the design, types and boundary checks. Favor laws that govern arbitrary histories, protect irreversible decisions or let components rely on each other without knowing each other's implementations. A long proof may replace many independent arguments. A short one may just repeat a branch.

- **Production proofs.** Keep one executable definition. Prove it directly or through mechanical extraction. A proof of a separate model applies to the implementation only through a demonstrated refinement. For Rust proofs, see [Verus and the available temporal algebra](references/verus.md).
- **Protocols.** Look for a legal execution that evades an obligation. Explore the actual transition over small finite domains, including failures, reordered events and recovery. State the bounds. Use a finite argument when it suffices. Prove eventual progress when the promise depends on how steps compose over an infinite run.
- **Boundaries.** If the likely failure is a skipped check, wrong input or missing event, stop strengthening the callee. Enforce the handoff by construction, prove the caller or exercise the real boundary. Name any residual assumption and the evidence for it. For extracting decisions or retiring tests, read [kernelization and test demolition](references/kernels.md).

Stop extending a proof when it would mostly constrain harmless implementation choices or leave the important failure untouched. Direct the next effort at that failure. Do not lower a required guarantee to make verification easier.

## Challenge the result

To assess a proof boundary, try to cause the same observable failure three ways in disposable isolation: change the implementation alone, change its caller, then change the implementation and its nearest specification together. Include shared policy inputs. What independent law or observation still objects?

Put recurring obligations in the ordinary gate. Check that it reaches the intended production symbols and rejects a plausible bad edit for the right reason. Reject vacuous premises, silent exclusions, stubs, stale generated input and unreviewed assumptions. Review changed propositions even when labels survive. Judge maintenance cost by the independent facts a future change must revisit, including those in callers, adapters and trusted tools.

Erase proof machinery from the runtime path. If verification displaces an optimized primitive or changes ownership, keep the original as a performance control and measure through the adapter. Prefer a reusable library contract to a slower reimplementation. Recheck the same laws after optimization.

For a costly operation with a small contract, flag opportunities for superoptimization. Consider a small verified result checker. Prove equivalence separately from optimality, name the objective and search space, check call-site preconditions and recheck machine-code proofs when bytes change. A search timeout establishes no lower bound.

Link consequential claims to their contracts or independent checks. Report the guarantee, evidence and boundary. Distinguish proof, exhaustive checking within stated bounds, sampled observations and inference.
