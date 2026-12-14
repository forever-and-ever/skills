---
name: project-audit
description: "Run independent, read-only audits of a project or subtree and combine their evidence into one prioritized report. Choose among domain model, complexity, correctness, tests, documentation, release readiness, and superoptimization opportunities. With explicit authorization, apply fixes in dependency order and repeat the audits until no material findings remain."
---

# Project Audit

## Mandate

Convene the applicable reviewers against one case, let each assess its own remit independently, and compile one judgment. Under explicit `execute` authority, drive the case to its fixed point.

For each artifact, ask whether you would build it today. Prefer deletion, consolidation, or derivation when they preserve the contract. Apply the same test to anything you propose adding.

Project Audit orchestrates and compiles. It performs no audit itself and prescribes no reviewer's method. In `report` mode it has read-only authority over the repository, and reviewers write only their own worklogs and reports.

## Case

The case is fixed before any reviewer starts: the repository root, the source revision, a hash of the uncommitted changes, the scope, the user's constraints, the charter, and the selected reviewers. None of these may change during a run.

The charter and the public contract belong to the user. A reviewer may report contradictions in them, show that they lack authority, or identify a breaking change that actual use argues for in a future major version; neither a reviewer nor the coordinator may revise them.

Coverage is complete relative to the case: every material surface in the chosen remits is judged or recorded as uncovered. The coordinator invents no feature, audience, platform, or obligation that the charter lacks.

## Reviewers

The reviewers live under [skills/](skills/):

- `audit-domain-model`: the domain model
- `audit-complexity`: implementation
- `audit-correctness`: correctness
- `audit-tests`: tests
- `audit-doc-necessity`: which documents deserve to exist
- `audit-doc-accuracy`: documentation truth
- `audit-release`: release fitness
- `audit-superoptimization`: superoptimization candidates (report only)

The doctrines under [doctrines/](doctrines/) inform the reviewers; they are not audits.

Run the audits the user names. Otherwise, inspect enough of the repository to choose the relevant audits and explain each inclusion or omission. A campaign outside the selected reviewers, such as Bare Metal ALARA, may be named in a disposition but never runs silently.

## Procedure

### 1. Convene

Create the run directory, with the case in `case.md` and one subdirectory per reviewer:

```text
/tmp/project-audit-<repo>-<run-id>/
```

### 2. Recover the charter

Run `$clique-fold` over the declared surfaces, such as READMEs, help text, the public API, package metadata, and configuration schemas, and over the code's external boundaries, with:

- `subject`: the claims and invariants each item establishes, and where items contradict one another
- `columns`: `claims | invariants | contradictions`

Where sources disagree, a formal specification outranks declared claims, and declared claims outrank the code's behavior. Add the known-bad behaviors the user names. Write the charter to `case.md`: claims, invariants, known-bad behaviors, and open contradictions. Put its authority questions to the user, who settles them or lets the coordinator proceed with them open. The charter is derived for the run and never committed.

### 3. Dispatch

Launch one worker per reviewer, in parallel when the environment permits. Give every worker the case and charter, the exact skill to follow, `report` mode, read-only authority over the repository, its own subdirectory, and no conclusions from other reviewers. A reviewer may run as several workers over a partition of the scope when that is faster; compilation joins them.

Use the strongest read-only enforcement available. Without enforcement, state the boundary explicitly and verify afterward that the source identity is unchanged.

Each reviewer follows its own skill; Project Audit adds no checklist. A worker that fails or drifts leaves an explicit hole in its remit; do not improvise its judgment in the parent.

### 4. Compile

After every worker has finished, run `$clique-fold` over the reviewers' reports and ledgers, with:

- `subject`: each finding and clean judgment, its evidence, and the root cause it shares with other findings
- `columns`: `reviewers | severity | root_cause | disposition`

Produce one register ordered by priority, not a concatenation of reports. Keep each finding's evidence and originating reviewer. Merge findings that share a root cause, keep distinct findings distinct, and expose contradictions between reviewers. Keep clean judgments, so that an absence of findings is not mistaken for an absence of inspection.

When one deletion, fusion, or derivation resolves findings from several reviewers, record it once, stating what it retires before any irreducible addition. Size is not severity, and deletions are not counted.

List superoptimization candidates separately from defects. They do not block release or require another audit pass. `audit-superoptimization` has no `execute` mode. A search or benchmark requires separate authorization.

### 5. Execute

Only under explicit `execute` authority, and only after the judgment exists, run the convened reviewers' `execute` modes one at a time, in dependency order: `audit-domain-model`, `audit-complexity`, `audit-correctness`, `audit-tests`, `audit-doc-necessity`, `audit-doc-accuracy`, `audit-release`. Each reviewer refreshes its report against the current tree first, as its skill requires. An authority question stops the loop until the user answers it.

Then reconvene the selected reviewers in `report` mode against the new source identity, and repeat until the reviewers find nothing material: the case's fixed point. Delivery, such as `$seal`, is a separate act the coordinator never invokes.

## Severity

Severity is the credible consequence of leaving a finding in place within the case. It does not reflect the prestige of its remit, the cost of its fix, or the intensity of a reviewer's prose.

- `critical`: credible catastrophic or irreversible harm, fundamental compromise, or a product unsafe to release or operate; the affected release or operation stops pending containment, while coverage continues
- `high`: a material breach of a core contract, or serious harm to correctness, data, security, privacy, the user's system, or release integrity; closes before the affected release or use
- `medium`: a real defect with bounded reach or recoverable impact; warrants deliberate correction but does not by itself invalidate the product
- `low`: a genuine, localized defect with limited consequence; worth correcting, and more than a disagreement of taste

No remit has a ceiling or floor: documentation can be critical and architecture low. Weak evidence does not make a grave consequence `low`; record the uncertainty separately. Severity and priority are distinct: order the register by judgment over the whole case, not by a scoring formula.

## Judgment

If the user selected `audit-release`, include its verdict on the final candidate. Otherwise report the result of the selected audits without issuing a release verdict.

Write `/tmp/project-audit-<repo>-<run-id>/judgment.md`:

```markdown
# Project Audit Judgment: <case>

## Case

source_identity:
scope:
user_constraints:
selection:

## Charter

claims:
invariants:
known_bad:
contradictions:

## Remit

reviewers_completed:
reviewers_incomplete:
reviewers_omitted:

## Register

| priority | severity | reviewers | finding | consequence | evidence | disposition and dependencies |
|----------|----------|--------|---------|-------------|----------|------------------------------|

## Superoptimization candidates
## Authority questions
## Residual unknowns
## Execution

iterations:
fixed_point:
verdict:
```

The order of the register is its priority. Evidence stays traceable to the reviewers' reports and to repository anchors. A disposition may name dependencies or a later campaign; it authorizes nothing.

Return the judgment path and a concise account of the verdict, and keep every reviewer's worklog and report beside the judgment.
