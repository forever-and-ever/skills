# Kernelization and test demolition

A test is a claim plus the machinery that gets you to the observation. A proof may subsume the claim while the machinery exercises a different contract. Account for both before deleting either.

## Find the cut

Read several failures backwards from the irreversible effect. What authorizes removing the only copy, consuming the credit, committing the new head, publishing a count? Find the smallest piece of production code that can own that decision *and its evidence*. Count facts crossing the cut. If it needs a dozen booleans describing the world, move the cut or fix the nouns.

- **Custody.** Carry the actual cleanup closure, worker or pending write through a sum type. Parameterize over payloads you need not inspect. A theorem that the same arbitrary value leaves through exactly one exit plus a non-cloneable Rust owner beats a theorem about an ID in a parallel ledger. Check reacquisition and restart separately.
- **Order.** A request ID answers “which work?”, a connection epoch “which authority?”, a generation “is the result still wanted?”. Discarding interest need not cancel work: a late resource may still require cleanup. Ask what happens to that resource, not only whether the result can reach the screen.
- **Effects.** Rejection and lost acknowledgement can produce the same message but permit different next actions. Return the permitted effect, carrying its operands. Keep observation and commitment inside the same lock or transaction. A pure plan made before the lock is not commit authority.
- **Transformations.** First delete freedom no caller uses. One removed range can drive text, metadata and counts. State whether the marker is inside the cap; check rounding at the actual encoding boundary. Two plausible budgets are two different contracts.

## Compose across a boundary

For each distinction the implementation keeps, ask what future observation could tell the cases apart. After a definitive rejection, retrying cannot duplicate the rejected effect. After a lost acknowledgement, it can. If nothing distinguishes two cases, try merging them.

When every producer must work with every consumer, look for one invariant each producer establishes and each consumer can use without knowing the producer. Check that the actual handoff preserves it. Try a third participant: can it join by discharging a local obligation, or must old pairings be proved again?

Keep representation lemmas near the code they describe. Judge a proposed rewrite by what a later maintainer can change without reopening unrelated proofs. If the simplification depends on dropping an observable distinction, name the behavior that would change and seek a decision on that contract.

## Attack the law

Try doing nothing. Then try always taking the cheapest legal-looking exit. “Never over budget” admits allocating zero. Conservation plus “unused capacity implies every request is satisfied” still permits starvation. Add a comparison between unsatisfied and largest grants. For measured quantities, balance *signed* receipts against charges and releases; a saturated sum can hide loss.

Prove the observable, not your loop. One way to specify an interval union is to count uncovered instants; an implementation can peel sorted intervals backwards. The bridge is the invariant “unaccounted time is one prefix.” The expensive definition belongs in erased proof code. For a state machine, look for what must still be true after an arbitrary prefix of events. Proving each branch matches its own description is weaker.

In disposable copies, break a boundary, swap identities, lose the residual, or reorder a cancellation. Require a failed proof obligation, not just a syntax error. Then change **both** the code and its nearest contract to a plausible wrong rule. What independent evidence still objects? Example: accepting expiry equal to now can agree with an edited comparison but cannot preserve a ledger of strictly live receipts. Keep a second invariant or independent intent witness when the first law could drift this way.

## Delete by implication

For each cluster ask: “Given these inputs, could this assertion fail while the theorem holds?” If yes, locate the uncovered cause. Common survivors:

- The adapter swaps same-typed fields. Give them opposite values in one witness.
- A gesture requires an earlier action to expose the hit target. A line with no assertion can be load-bearing setup.
- A commit races cancellation, the process dies, or a receipt is replayed. Keep the smallest real interleaving or restart that crosses the boundary.
- The contract allows several answers but the product promises one. Keep the discriminator or strengthen the law.

Retire fully implied examples, obsolete helper domains and duplicate witnesses. Re-run the survivors. For migration confidence, compare the old and new production functions in disposable isolation over small complete domains plus extreme values. Report bounds. Agreement is evidence of compatibility, not intent; don't enshrine the old code as a permanent oracle.

Measure the hot adapter as well as the pure core. Erasure makes lemmas free, not representation changes: converting every nanosecond span via wide division can dominate a short walk. Optimize the common path under the same contract and retain exact fallback. Count the proof and adapter code you added alongside the tests you removed. A larger result needs a better guarantee, not a prettier coverage number.
