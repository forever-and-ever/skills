---
name: clique-fold
description: "Cover a repository or corpus exhaustively across context limits. Group evidence by question, track coverage and combine findings into a resumable review. Use when every item in scope must be accounted for."
---

# Clique-fold

State the question and what would count as an answer for each item. Record the source revision, including local changes, or identify the corpus version. Build a manifest of everything in scope. Record exclusions and any later changes to the manifest with their reasons. Distinguish material consulted as evidence from material reviewed in its own right.

A clique is the material best read together to answer one question. It can cross directories, share items with other cliques or cover the whole manifest. Size it to leave room to reason about the evidence. Split large items at meaningful boundaries and account for every relevant part. Respect any budget the caller sets.

Before moving to the next clique, record the conclusion, links to the evidence, remaining uncertainty and dependencies. An item counts as covered only when its relevant contents informed a recorded judgment. Group items that share a judgment if the record still identifies every member and explains why the same reasoning applies.

Fold related conclusions into an answer to the original question. If the summaries exceed the available context, combine them in stages, retaining the evidence links and open questions. Examine interactions across cliques, especially where one conclusion assumes what another must establish. Reopen sources whenever a new question, conflict or gap requires it. If the evidence changes, revisit dependent conclusions and update the coverage record.

Keep enough state for another session to resume without repeating settled work. On resumption, check the source identity before reusing conclusions. Use the caller's worklog or a private file under `/tmp` and give its path. If writes are unavailable, return the record inline and state that resumption depends on retaining it.

Deliver the conclusions and a coverage ledger in the caller's requested form, if any. Distinguish a clean result from an unexamined item. Identify any missing material, unresolved questions and conclusions they could change. Claim exhaustive coverage only when every item in scope is accounted for and every relevant part has been examined.
