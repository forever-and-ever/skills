# Compositional refinement

Start with an observer. What can a client, another writer or a later recovery distinguish? Include refusals, uncertain outcomes and effects without acknowledgements. A function from input to successful return cannot describe a crash after commitment.

Define a history as a sequence of observable events. Name the initial states, legal steps and permitted observations. A safety property must hold after every finite prefix. State separately which actions must be enabled and what must eventually happen under which assumptions. Trace inclusion alone admits a machine that stops.

## From objects to obligations

A semantic definition says what an object means. A specification says what a participant owes. A refinement proves how an implementation meets that obligation. Keep the three distinct.

Consider sorting a file too large for memory:

- **Objects.** Begin with finite sequences, concatenation and a total order on keys. Distinguish occurrences by their input positions, even when values are equal. A run represents a sequence from one contiguous input interval.
- **Root promise.** Every input occurrence appears exactly once. Keys are nondecreasing. Equal keys retain input order. Empty output on nonempty input fails even though it is sorted.
- **Decomposition.** Partition the input into adjacent intervals covering it exactly. Sort each run stably. Merge adjacent sorted runs, taking the earlier run first on ties. Prove the merge preserves all three clauses. Induction on the merge tree then gives the file-level guarantee. Merging by whichever run finished first needs a different proof.
- **Representation.** Positions can be ghost data. An implementation can change buffer layout, vectorize comparisons or schedule independent merges concurrently without changing the root promise. Measure throughput at a fixed memory budget. Prove the buffers implement the same merge and account separately for short reads, write failures and publication.

The object hierarchy need not match the module tree. The specification hierarchy need not be a tree at all: every merge can draw on the same sequence laws.

## Refine a representation

Map concrete state to the facts the observer can distinguish. Prove that initialization establishes the map and that each concrete step preserves it. An internal step may leave the abstract state unchanged. For a deterministic update, prove:

    view(update(s, e)) = step(view(s), e)

For nondeterministic behaviour, exhibit an allowed abstract transition with the same observations. Account for each branch that returns an error or loses contact. Induction lifts the step proof to histories. If two states count as equivalent, show that subsequent admissible operations cannot tell them apart.

A compacted journal need not contain the original prefix. Its restoration must agree with folding that prefix, including the active selection and retained settings, under any continuation. State what expires, such as worker-local handles. Show why dropping a transition cannot affect another participant.

## Compose participants

At a handoff, write the consumer's premise in the producer's vocabulary. Prove it from the producer's guarantee and the actual transport or conversion. Carry identity, order and lifetime across the boundary. If both parties depend on each other, establish the shared invariant initially and preserve it on each step; circular promises prove nothing.

A host may prove that it retries only authorized invocations. The tool must separately justify its classification under partial execution and interference. A read that spends quota needs a law about quota. A durable commit and a delivered reply are different events.

Share a theory when a second component can use its theorem by supplying a local interpretation. Keep domain facts with their owners. A useful dependency graph ends at observable promises in one direction and at production functions or explicit assumptions in the other.

## Challenge the specification

Exhibit a legal history that exercises the guarantee. Try a stale identity, a repeated effect and an implementation that always refuses. Change the implementation and its nearest contract together: which more abstract theorem or independent witness still fails? If none does, the contract may only describe the implementation.
