# Arachne — Source-to-question mapper

Last reviewed: 2026-12-10.

Arachne inspects eligible source structures and proposes the question families
and typed plans they might support. It is a source/query mapping component,
not an agent, answer generator, autonomous rule learner or source editor.
The weaving name is an optional memory aid for connecting source structures
with possible question paths.

## Inputs and outputs

Use a local sealed ledger, a host-selected delivery profile and optionally a
question. The mapper scans fresh eligible body text through overlapping bounded
inspection windows, using the existing Shamash excerpt iterator. No blank lines
are inserted and no source bytes are reformatted. It retains the source ID,
revision hash, raw file SHA-256, body character coordinates and body-projection
UTF-8 offsets for every proposed field. The coordinate space is explicitly
`body-text-no-headings-v1`; these offsets are not raw HTML-file offsets.

The mapping has `answer_supported:false`, `truth_verified:false` and
`execution_authorized:false`. Names, clocks and complete date fields can produce
finite question families. A requested interval can produce a proposed native D6
plan when exactly two Date fields are available; the caller must confirm their
roles before execution. It does not enumerate all English paraphrases or infer
an omitted year, timezone, actor, authority or supersession link.

This is on-demand plan assembly from source structures. New records can yield
new labels, entities and combinations without a topic-specific answer table.
Question families remain bounded by the implemented grammar. An unfamiliar
question can still require clarification or an extension.

## Native entry points

```sh
mplpb-combined question-map PATH_TO_LEDGER --question 'What can I ask?'
```

```python
from mplpb_answers.arachne import question_map, check_map
mapping = question_map('PATH_TO_LEDGER', question='How many days between the dates?')
# Inspect the proposed roles and source pins. This call does not answer the question.
current = check_map('PATH_TO_LEDGER', mapping)
```

The local MCP tool `mplpb_question_map` accepts a host-authorized `corpus` key
and optional `question`. It cannot change the host profile, read an arbitrary
path, grant permissions or edit sources. An external profile that does not admit
body interpretation returns no body-derived fields. See [MCP](MCP_AGENT.md).
The machine contract is [arachne.json](../.well-known/arachne.json).

## Bounded reader integration

The native named-body verifier can recheck short inline Name and time fields
separated by explicit periods or semicolons. Overlap retains fields crossing
an inspection-window boundary; exact source spans remain unchanged. Whitespace
alone cannot turn glued labels into separate fields. Ambiguous period endings
for initials, conventional abbreviations and lower-case/digit continuations
remain incomplete; they cannot supply a truncated entity name. Existing line fields stay
on their original route. Scope, quotation, reporting, qualifications, conflicting
values/entities, source freshness and atomic witness budgets are still checked.
This integration is limited to existing named-body proof rules; a proposed
arbitrary field family does not automatically extend native source grammar.

The calendar parser accepts one terminal sentence period on an otherwise
complete supported date. Citations keep the punctuation. Partial, qualified,
impossible and timezone-ambiguous dates remain unsupported. Decision date,
effective date, request time and Git revision order remain distinct roles.

## Approved and Held: review before action

The map attaches a `held_candidate` review notice to an Approved source when a
separate eligible source declares Held for the same explicit Name. Native exact-field
verification checks the name/status, optional decision date and any Hold reason.
The notice links both source hashes and exact spans. It states when a reason is
missing. Multiple holds stay visible; older, equal-date and undated candidates
keep their chronology instead of disappearing behind a newest-wins rule.

These are map annotations on the approval, not edits to the original approval.
`review_required:true`, `source_status_changed:false` and
`execution_authorized:false` remain explicit. Forged or stale maps fail recheck;
a source change during inspection clears every notice.

## Authority and preserved failures

A later date or source connection does not retire a record or authorize an
effect. Declared correction windows and exact predecessor pins remain the
native authority for source revision views. Chronos navigates typed project
and source timelines; its index must be fresh. A stale index withholds details.

The original four-gate diagnostic remains preserved at its original freeze.
The candidate recovers its long inline-time case and its punctuated date
arithmetic. The unchanged automatic-cancellation case remains failed because
ordinary cancellation prose alone does not create an authorized retirement.
The new component's checks and any release decision are separate from an
independent black-box qualification or general usability claim.

The separately versioned [Switch held-candidate-v2 contract](SWITCH_TEST.md)
checks this review-notice behavior and passes11/11 in the authored replay.
The original retirement requirement still scores10/11. Both results remain.
[Calendar Calculator](CALENDAR_CALCULATOR.md) is the source-bound native D6
component used for supported date arithmetic.
