---
name: verification-first
description: Verify consequential deterministic behavior on the implementation that ships. Use when developing, changing, optimizing or reviewing code with a correctness contract, especially authority, durable effects, transformations, resource bounds and concurrency. Skip prose and cosmetic edits.
---

# Verification first

**Ontology → semantic objects → specifications → implementation.** Design from the top down. Prove from the leaves back up.

1. **Find the mathematical ontology.** If the implementation vanished, what would still exist? Name the objects, relations, operations and observers. Decide what makes two outcomes distinguishable, including under later use. A distinction belongs in the semantics if some permitted use can expose it. Before merging two cases, ask what a client could do next that would tell them apart. Keep distinctions needed only for implementation out of the public contract.
2. **Formalize a hierarchy of meaning.** Start with the smallest shared vocabulary and its laws. Construct richer objects from simpler ones. Give each domain an explicit interpretation of the common theory. Prove a shared law once; prove that each interpretation satisfies its premises. Unify by meaning, not by similar data layouts.
3. **Derive a hierarchy of specifications.** State the observable promise at the root, independently of any algorithm. Decompose it into local guarantees and the assumptions they discharge for one another. Follow each promise through the code that makes it true. Prove that the parts suffice together, including the handoffs between them. Each premise must follow from a proved guarantee, hold by construction, or remain visible as an assumption. A verified decision protects an effect only if every path to that effect must honor it. Cover failure, interference and progress where relevant. A proof that permits refusing every request is usually proving the wrong thing.
4. **Derive the code.** Within the authorized scope, replace any representation, algorithm or subsystem that fights the theory. Diff size carries no weight. Preserve the promises and the evidence that could refute the replacement. Establish a correct baseline. Respect the resource envelope. Among designs with equally simple proof obligations, seek the fastest measured implementation on the relevant workloads.

On a fresh repository, trace one consequential promise all the way down to the code that enforces it. Then reuse that structure for the next promise. For a local change the chain may take a sentence. For interacting components, read [compositional refinement](references/refinement.md).

## Prove the implementation

Keep one executable definition. Prefer a type or constructor that closes every path to the effect. Bind the evidence to the exact value, scope and lifetime it authorizes. Check deserialization, cancellation, stale work and other ways around the constructor.

Judge proof simplicity by the independent facts needed, including those moved into callers, adapters and trusted machinery. A shorter script alone earns nothing. A longer lemma can pay for itself by making future changes local. If a resource constraint forces a more complicated proof, identify the measured need and isolate the extra obligation.

Where the types leave a consequential obligation:

- Prove the production function directly or through mechanical extraction. A handwritten model is design evidence, never a proof of the implementation. For Rust, default to [verus-1337](references/verus.md).
- For small protocols explore the actual transition function on a finite state space, including reordered results, failed effects and recovery. State the bounds. Exercise storage, transport and scheduling assumptions at their real boundaries.
- For complicated optimization, consider proving a small checker for each result. Prove semantic equivalence separately from optimality; name the objective and candidate space. Measure machine performance.

Erase proof machinery from the runtime path. Recheck the same laws after optimization. Do not add a runtime mirror, dependency stack or general framework to verify a trivial change.

When extracting a kernel, composing proofs or replacing examples with laws, read [kernelization and test demolition](references/kernels.md).

When a small contract covers substantial repeated work, flag the opportunity for superoptimization. Identify choices the caller leaves open and how to verify a cheaper implementation. A search can vary intermediate representations across function boundaries if it preserves all observable effects. Check the preconditions at the call site, including memory access and aliasing. Recheck proofs about machine code when the bytes change. A search timeout establishes no lower bound.

Make recurring obligations part of the ordinary gate. Check that it reaches the intended production symbols and fails on a plausible bad edit in disposable isolation. Reject vacuous preconditions, silent exclusions, stubs, stale generated input and unreviewed new assumptions. Keep integration tests for the parts outside the proof.

Report the guarantee, evidence and boundary. Distinguish a universal theorem, exhaustive checking within bounds, sampled tests and an unverified inference. Prefer a precise smaller claim to a large proof of the wrong program.
