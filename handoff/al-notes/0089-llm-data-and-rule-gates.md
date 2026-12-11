# Al note 0089: MPLPB rules and LLM data

Last reviewed: 2026-12-11.

- Author / role: Al; explanatory note and publication audit. A role label is not authentication.
- Reviewed main: `8a0e23b4987dfdd66c5084198c0e76f073a12c0a`.
- Authorization: Mitchell said “Make a note of it”, clarified “It’s comparing mplpb to llm one does data the other rules”, then said “You can push it check an$ make sure we have anything local that needs to push”.
- Scope: publish this clarification and audit local publication state. No runtime change, new experiment, study release or merge authorization is implied.

## Central comparison

Mitchell clarified the intended comparison: an LLM works through data and context; Combined MPLPB enforces explicit rules at implemented software boundaries.

A search-grounded LLM receives retrieved pages, earlier turns and corrections as input. Those inputs influence its generated answer. Combined MPLPB checks defined conditions—such as source eligibility, evidence identity and answer admission—and can reject an operation when its implemented conditions are not met. The important difference is where the constraint takes effect: guidance within generation versus a check that determines admission.

Both systems use data and rules. The distinction concerns the mechanism enforcing a particular boundary, not a claim that language models contain no rules or that MPLPB contains no data.

## Continuity and correction

External records make continuity recoverable. Executable gates enforce defined boundaries. Retained first failures make repairs inspectable.

Conversation history alone is not durable failure retention: it can be truncated or unavailable in another session. Retrieved corrections ordinarily change inference context rather than retraining model weights. MPLPB's pinned artifacts can preserve the first failure, separate fix, retest, regression, tested version and actual shipping record outside the conversation.

An enforced gate can reject a covered operation through its controlled path. That is not a guarantee that every model statement is true, that every route is gated, or that the implementation has no bugs. Specific guarantees require specific code and evidence.

Nabu is the catalog and guide that lets people discover, understand and selectively adopt these components; the ledger and strict reader are parts of the modular system.

## Source and limits

Prompted by the outside Google summary supplied by Mitchell in this conversation, followed by his clarification about data versus rules. The summary's links and claims were not independently audited for this note. This records the comparison and its technical limits, not an independent endorsement, benchmark result or changed study status. Existing holds remain unchanged.

## Publication audit

The [audit receipt](reviews/0089-local-publication/AUDIT.json) separates live GitHub reachability from cached site references. All 35 local Combined branch tips and all four B-Tests branch tips were reachable from freshly fetched GitHub branches. Two clean site checkouts could not authenticate to their hosting Git remotes; their cached references are not fresh publication proof. Generated build folders and a partial diagnostic snapshot were preserved, not staged as source changes.

The [packet](packets/0089/llm-data-rule-gates-note.zip) retains the original local note, this publication copy, the audit and prior public native34 readback/CI receipts. No new benchmark was run for this note. Betty may audit her own workspace under Mitchell’s separate relay; she should not duplicate or overwrite this publication.
