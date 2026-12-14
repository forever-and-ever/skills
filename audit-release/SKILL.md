---
name: audit-release
description: "Assess whether a specific release candidate delivers its stated behavior on supported targets. Return RELEASE or HOLD with evidence for that candidate. A verdict does not authorize publication."
---

# Release audit

What will someone who receives this artifact be able to do without the author's machine, account or help?

Identify the candidate by source revision and local changes, resolved dependencies, toolchain, build configuration, artifacts, targets and distribution path. Record enough to distinguish the bytes inspected from a later build. A verdict applies only to the candidate and scope examined.

Establish what the product promises from its public contracts, packaging, documentation and the user's instructions. Distinguish a supported path from a development convenience. Do not add requirements merely because another product supports them. If an ambiguity affects the verdict, name the decision required.

## Verify the claims

Use `$clique-fold` for exhaustive coverage. Follow each material claim from its inputs through the release build to the distributed artifact and its behavior. Run the project's release checks where possible. A configured check provides no evidence until it runs; a passing check covers only the configuration and paths it reached.

Inspect what ships, including generated content, dependencies, their provenance and licensing, entry points, permissions and unexpected private material. Trace concerns to their effect on a claim or on the user's system. A credible risk of serious harm blocks release even if the product makes no explicit promise about it. Check for failures between components that passed separately.

Apply `$product-doctrine` for the target. In a clean, isolated environment, start where the recipient starts. For a library, build a downstream consumer outside the repository. Vary assumptions inherited from the author that could affect the result, such as locale, filesystem layout, prior state or network access.

Exercise first use, ordinary operation, failure and recovery, promised upgrades or migrations, and removal as applicable. Account for changes to the user's data and anything left running or installed. Use `$x11-gui-testing` for Linux GUI trials. Never use the live desktop, profile, credentials or user data as fixtures. If isolation or a supported target is unavailable, state which claims lack evidence.

## Verdict

Return `RELEASE` only if every material claim in scope has credible evidence and no blocker remains. Otherwise return `HOLD`. For each blocker, distinguish a demonstrated failure, missing evidence and an unresolved decision. State the consequence, evidence and what would clear it. Several minor failures can expose one material defect. Explain why any remaining risk does not block release.

A partial review cannot clear the whole product. Report serious risks as soon as they are credible. Do not reproduce secrets in the report.

Report the smallest set of changes or checks that would resolve the blockers, in dependency order. Modify the repository only with explicit authorization. After changes, rebuild from clean inputs and repeat the affected checks on the resulting artifacts. Signing, publication, deployment and destructive operations on user data require separate authorization.
