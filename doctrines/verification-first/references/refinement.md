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

## Challenge one promise in three places

Suppose a journal accepts up to 32 distinct frames and must refuse the next without changing the journal. Fill it with 32 distinct entries, submit one more and check for refusal with the original contents intact. Replay that history against three independent edits:

| Edit | What could detect it? |
| --- | --- |
| Admit one frame beyond the supplied limit. | A proof of the admission arithmetic for any limit. |
| Pass 33 from the caller. | A proof of the caller or a check through the public interface. |
| Change the constant used by the code, specification and fixture to 33. | A product constraint or peer independent of that constant. |

Check that the history reaches the decision. A tighter byte limit could reject the last frame before the count matters. A violation possible only under a more general precondition can still refute the local law; it need not be a reachable product failure.

## Challenge progress

Name the particular request, lease or generation and what discharges it. Distinguish possible completion, inevitable resolution, success and a deadline. Exhibit a reachable pending obligation and a continuation consistent with the assumptions. A proof about an impossible request or an empty set of fair runs is vacuous.

First try to keep taking legal steps without discharging the obligation. Restart a frame deadline on every update. Each step schedules a frame, yet frequent updates can postpone every offer. A useful law allows coalescing: a visible change leads to an offer of the then-current frame. It need not display every intermediate value or guarantee receipt.

A natural-number rank that decreases on each service turn bounds the number of turns if it never increases between them. It does not show that another turn occurs. Weak fairness says that a continuously enabled action eventually occurs. Justify it for the inputs, not the desired outcome: assume that a ready queue gets service, not that a particular request wins. Suppress a wakeup or delay a reply. If the proof excludes the resulting execution by assumption, check that assumption at the driver boundary.
