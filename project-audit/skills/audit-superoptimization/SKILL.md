---
name: audit-superoptimization
description: "Identify kernels worth superoptimizing in a codebase, profile or verified component. Rank search opportunities by workload impact, freedom of implementation and cost of checking the result. Use to nominate candidates, not to run an optimization campaign."
---

# Superoptimization candidates

Find expensive work with a small contract and room for a different realization. A kernel is any replaceable region: a dependency chain, loop, function, or several stages whose intermediate representation need not survive. Its boundary need not coincide with a source symbol.

This audit is read-only. Use existing evidence. Nomination does not authorize benchmarking, synthesis or implementation changes.

## When to nominate

During ordinary work, flag a candidate in one sentence if you can name **what repeats, what may vary, and how to check a replacement**. Do not start a full audit. In a requested audit, follow both leads:

- From cost to law: start at a measured bottleneck or a defensible multiplier such as bytes per frame, calls per request or reuse across clients. Isolate the smallest obligation responsible for the cost.
- From law to cost: start at a new invariant, proof or small executable oracle. Find its callers. What do they pay for that the contract does not require?

Check whether deleting work, changing the algorithm or moving the boundary would dominate a faster implementation. A hot loop waiting on memory may have no useful instruction-level opportunity. A rare input can still govern tail latency.

## Recover the freedom

State the legal inputs, the outcomes the caller can distinguish, and the effects that must be preserved. Include relevant errors, aliasing, accessible memory, ordering, numerical tolerance and loop-carried state. Separate facts established by the caller from preconditions a fast path would have to test. Challenge the algorithm, not the promise.

Look for a value whose *meaning* matters but whose encoding does not. For example, if a byte classifier feeds only equality and table lookup, the class numbers are free to change provided equality, table layout and boundary state change together. A search over instructions with fixed class numbers would miss that freedom.

Other leads include serial dependencies introduced by a choice of coordinates, small truth tables, redundant conversions, results nobody observes, and sharp cost changes at size or alignment boundaries. Name a specific alternative or a cheaper related operation. “Try SIMD” is not a hypothesis.

## Rank by what could matter

Ask what the workload would gain if the region cost nothing. Use critical-path time for latency and aggregate work for throughput or CPU cost. Do not add overlapping savings. Separate measured cost from inferred frequency and unknowns. Discount setup, dispatch, tails, short inputs, maintenance and the likely lifetime of a specialization. Rank by credible gain relative to search and verification cost, not local speedup.

Name the target and input distribution. On x86-64 distinguish the available ISA extensions from the CPU that prices them. A cross-platform candidate can keep a portable implementation behind the same contract. Include dispatch and fallback obligations in the comparison. A faster bulk loop can lose on the common short call.

## Report

Give the scope, revision, evidence used and gaps. For each ranked candidate give a source anchor, workload and cost evidence, contract, free choice, and the cheapest experiment that could rule it out. Explain how to verify the replacement on the code that ships. Return no candidates when none earn further work.

Keep three claims distinct: the replacement satisfies the contract; it wins on a named workload; it is optimal in a stated program class under a stated cost model. A search timeout proves no lower bound. A proof about particular machine bytes must be rechecked when those bytes change.

In a project audit, put the shortlist in the assigned directory. Opportunities are not defects or release blockers. Hand off actual broken promises separately. For an authorized follow-up, use `$verification-first` for correctness and `$bare-metal-alara` for the measured campaign.
