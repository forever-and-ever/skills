---
name: audit-code
description: "Audit code and tests against the behavior they must preserve. Use for correctness, design, verification, test redundancy, or superoptimization candidates in a project or any part of it. Report first; edit only with explicit authorization."
---

# Code audit

What would you build if the implementation disappeared but its obligations remained?

Recover those obligations from the user's intent, specifications, public interfaces and actual use. Include failure behavior, compatibility and resource limits. Existing code and tests can reveal a requirement or share the same mistake. Where the evidence conflicts, identify the decision the user must make.

Derive a design before adopting the existing decomposition. Check it against the implementation for distinctions you missed. Follow a contract beyond the review boundary when needed to understand it. Keep proposed edits within scope. For exhaustive coverage, use `$clique-fold`. Group the code by the questions it must answer, including callers, tests and proofs in the same review.

## Compare designs

Minimize the independent facts needed to describe the behavior, implement it and show that it holds. Include the obligations a design transfers to callers, adapters and generators, and the assumptions it adds. A larger rewrite can be cheaper if one invariant replaces many local obligations.

Trace each consequential promise through the code that makes it and the code that relies on it. Can a caller reach a state the implementation assumes away? Can the implementation satisfy its contract while the product fails? Establish a defect with a counterexample, reproduction or concrete trace, including the input or interleaving. Run probes in isolation. Report credible risks of serious harm promptly and distinguish suspicions from demonstrated failures.

Apply `$style-doctrine` and `$formalization-first`, and `$product-doctrine` for effects on the user's system. Prefer a representation that excludes invalid states at every entry point. Difficulty proving a decision or testing it without extensive setup may indicate that state, effects or ownership are entangled.

Derive the evidence you would require without the existing tests. Under `$unit-test-doctrine`, compare each test's contribution with what the rest of the system already establishes. Before retiring a test, account for its unique inputs, setup, oracle and failure modes. A proof about a function may say nothing about callers, persistence or recovery.

For superoptimization candidates, identify repeated work, choices the caller leaves open and a way to verify a replacement. Rank likely gains to the workload against search and verification costs. Distinguish measured cost from inferred frequency. Name the cheapest experiment that could rule each candidate out. A shortlist may be empty and does not authorize a search or benchmark.

## Report and changes

Report the revision, scope and gaps. Group findings by cause and order them by consequence. Give the evidence, the smallest design that resolves the problem and how to check it. Distinguish broken promises from opportunities and proposed changes to the promises themselves.

Leave the repository unchanged unless the user authorizes edits. Before applying the report, recheck any evidence affected by intervening changes. If an authorized refactor improves testability, limit it to the obstruction. The design must make sense without the test. Preserve the agreed behavior and performance, run the project's checks and report what remains unverified.
