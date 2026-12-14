---
name: verification-first
description: Verify consequential deterministic behavior on the implementation that ships. Use when developing, changing, optimizing or reviewing code with a correctness contract, especially authority, durable effects, transformations, resource bounds and concurrency. Skip prose and cosmetic edits.
---

# Verification first

Build the theory before choosing a representation. Identify the failure that would matter most. Derive each component's contract from what the system owes its observers. A useful law rules out whole classes of wrong implementations. Include the positive obligation: denying everything, dropping everything or never completing must not pass for correctness.

For systems of interacting components, read [compositional refinement](references/refinement.md). Give each component a state abstraction, its assumptions and the guarantees it supplies to its neighbours. Prove that their actual handoffs satisfy the assumptions. Separate safety from progress.

Keep one executable definition. State the law independently of the algorithm. Prefer a type or constructor that closes every path to the effect. Bind the evidence to the exact value, scope and lifetime it authorizes. Check deserialization, cancellation, stale work and other ways around the constructor.

Compare designs under the same observable promises and resource limits. Minimize the independent facts needed to state the contract and prove the implementation meets it. Count obligations moved into callers, adapters, assumptions and trusted machinery. A shorter proof script alone earns nothing. A longer lemma can pay for itself by making future changes local.

Where the types leave a consequential obligation:

- Prove the production function directly or through mechanical extraction. A handwritten model is design evidence, never a proof of the implementation. For Rust, default to [verus-1337](references/verus.md).
- For small protocols explore the actual transition function on a finite state space, including reordered results, failed effects and recovery. State the bounds. Exercise storage, transport and scheduling assumptions at their real boundaries.
- For complicated optimization, consider proving a small checker for each result. Prove semantic equivalence separately from optimality; name the objective and candidate space. Measure machine performance.

Start with the simplest correct implementation. Optimize under the same law. Erase proof machinery from the runtime path. Respect the project's cost envelope; measure a plausible hot-path regression before trading performance for proof. Do not add a runtime mirror, dependency stack or general framework to verify a trivial change.

When extracting a kernel, composing proofs or replacing examples with laws, read [kernelization and test demolition](references/kernels.md).

When a small contract covers substantial repeated work, flag the opportunity for superoptimization. Identify choices the caller leaves open and how to verify a cheaper implementation. A search can vary intermediate representations across function boundaries if it preserves all observable effects. Check the preconditions at the call site, including memory access and aliasing. Recheck proofs about machine code when the bytes change. A search timeout establishes no lower bound.

Make recurring obligations part of the ordinary gate. Check that it reaches the intended production symbols and fails on a plausible bad edit in disposable isolation. Reject vacuous preconditions, silent exclusions, stubs, stale generated input and unreviewed new assumptions. Keep integration tests for the parts outside the proof.

Report the guarantee, evidence and boundary. Distinguish a universal theorem, exhaustive checking within bounds, sampled tests and an unverified inference. Prefer a precise smaller claim to a large proof of the wrong program.
