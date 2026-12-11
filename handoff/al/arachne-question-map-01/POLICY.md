# Arachne — Source-to-question mapper · prospective implementation scope

2026-12-10. Base: c8cdb454f4da7cc2c9e33b5885a14ab045c127f9.

Inspect eligible source bytes in bounded overlapping spans using the existing
Shamash excerpt machinery. Preserve source hashes and exact body coordinates;
never require the user to insert whitespace or rewrite a source.

Arachne maps source labels/types to possible question families and on-demand
plans. It never supplies answers, source truth, record edits or execution rights.
Typed date comparisons keep decision, effective, request and revision roles
separate. Time order alone does not establish supersession or permission.

The native reader may recheck narrowly delimited inline Name and time fields
through its existing same-body, scope, conflict, profile, freshness and witness
budget checks. Period/semicolon boundaries license the new inline grammar;
whitespace alone does not establish a field boundary. All source context is
retained. Quoted/conditional/ambiguous/counterevidence cannot be bypassed by a
shorter inspection chunk. A single final sentence period may be recognized by
the date parser, without changing the cited field bytes or admitting partial,
qualified, impossible or timezone-ambiguous dates.

Before code changes: retain the original frozen black-box result and new controls.
The original automatic-retirement gate remains failed unless the supplied
source actually establishes the authorized revision link. Do not change that
oracle or silently mark a proposal as a retirement to obtain a benchmark pass.

Proposed source changes are tested separately from baseline. No merge/release
unless qualification and exact-head required CI pass. Preserve all holds.
