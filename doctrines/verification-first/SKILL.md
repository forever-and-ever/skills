---
name: verification-first
description: Derive mathematical semantics and verify consequential behavior on the implementation that ships. Use when designing, changing, optimizing or reviewing code with a correctness contract, especially authority, durable effects, transformations, resource bounds, concurrency and progress. Skip prose and cosmetic edits.
---

# Verification first

**Derive the mathematical semantics first.** State what must hold independently of how to compute it. Design from the observable promise down to the representation. Justify it from the implementation back up. For a local change this may take one sentence.

## Derive the program

1. **Find the ontology.** If the code vanished, what objects, relations, operations and observers would remain? Two histories can look identical now yet permit different next actions. Merge them only if no permitted continuation can distinguish them.
2. **Build the theory.** Start with the smallest shared vocabulary and its laws. Construct richer objects from simpler ones. Prove a shared law once and show that each interpretation satisfies its premises. Unify by meaning, not by data layout.
3. **Derive the obligations.** Decompose the promise into local guarantees and show why they suffice together. Include failure, interference and progress where relevant. Check whether the specification permits refusing every request. At each handoff identify who supplies each premise, how the transfer preserves it and what remains assumed. A law for every limit does not establish which limit the caller supplies.
4. **Choose the representation.** Prefer types and constructors that enforce the laws on every path. Bind authority to the exact operands, scope and lifetime. Make a one-shot effect consume its authorization. Check deserialization, cancellation, stale work and alternate entry points. Within scope, replace any design that fights the theory. Preserve the promises, resource limits and evidence that could refute the replacement.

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

To assess a proof boundary, try to cause the same observable failure three ways in disposable isolation: change the implementation alone, change its caller, then change the implementation and its nearest specification together. Include shared policy inputs. What independent law or observation still objects? Surface proposed changes to the promise separately for authorization.

Put recurring obligations in the ordinary gate. Check that it reaches the intended production symbols and rejects a plausible bad edit for the right reason. Reject vacuous premises, silent exclusions, stubs, stale generated input and unreviewed assumptions. Review changed propositions even when labels survive. Judge maintenance cost by the independent facts a future change must revisit, including those in callers, adapters and trusted tools.

Erase proof machinery from the runtime path. If verification displaces an optimized primitive or changes ownership, keep the original as a performance control and measure through the adapter. Prefer a reusable library contract to a slower reimplementation. Recheck the same laws after optimization.

For a costly operation with a small contract, flag opportunities for superoptimization. Consider a small verified result checker. Prove equivalence separately from optimality, name the objective and search space, check call-site preconditions and recheck machine-code proofs when bytes change. A search timeout establishes no lower bound.

Report the guarantee, evidence and boundary. Distinguish proof, exhaustive checking within stated bounds, sampled observations and inference.
