---
name: audit-docs
description: "Audit documentation, examples and source comments for necessity, accuracy and omissions. Use to decide what to keep, remove, move or write. Report first; edit or delete only with explicit authorization."
---

# Documentation audit

If every document disappeared, what would each audience still need to know? Derive that set from the tasks people perform, the contracts they rely on and the decisions they could not cheaply recover from the system itself.

Compare those needs with what readers can find. For exhaustive reviews, use `$clique-fold`. Account for missing information as well as existing documents. Include examples, API documentation and comments that explain an invariant, safety condition or design decision. Exclude legal notices, fixtures, generated files and machine inputs from documentation cleanup.

Check claims at the point of use. Follow a procedure from its published starting point, an example through its public interface, or a safety claim to the code that must uphold it. Code and prose can disagree because the code is wrong. If authority is unclear, preserve the evidence and ask which behavior is intended. Flag accidental public interfaces rather than documenting them as commitments.

Give each necessary fact one authoritative home where its audience can find it, as close as possible to what it describes. Link from other entry points or derive copies mechanically. Move a few useful sentences rather than keeping an otherwise obsolete file. Check inbound links and how readers will reach the destination.

Report the scope, gaps and proposed changes in dependency order. For each material change, name the audience, consequence, evidence and destination of any information that must survive. Identify deletions that are safe only as a group.

Leave the repository unchanged unless the user authorizes the proposed kind of change. Recheck affected claims before editing. Establish the receiving text and repair references before deleting the last copy. If the necessary repair is outside the authorized scope, defer the deletion. Follow `$vox-nihili` for prose and `$agents-md-style` for repository instructions. Verify affected examples, links and documentation builds. Leave product behavior unchanged.
