# Editorial question diagnosis and first scope-binding comparison

Al Note 0035 `3c17fcb4a7141d7a340da8483eeacd93eceb5362`. Released
runtime `824d28ce71aafeb69abed1d615cb6081c7aaf365`. The prospective
freeze is `0dba81595882ccf02f102941304b3ff9e7df21ec`. The archived
candidate is `874a4d523a6a5d464b000ec196e78d66a54cfd00`, with SHA-256
`9676eaae328147c6f9713384402c4bd25b4fa97d630d9bc898f78b31879597ff`.

## The three #155 misses

All five original wordings reproduced the released
`interpretation_unsupported` result. With the same corpus, eligibility
and budgets, two positive questions could be expressed equivalently in
the shipped numeric route within their exact frozen snapshots.

| Positive | Faithful replay | Recognition | Editorial pointer | Target | Support |
|---|---|---|---|---|---|
| case-01 | Descriptive memorandum scope resolves to its unique printed number | Reached | Verified | One, verified | Three exact citations |
| case-03 | The specified attached footnote is the sole numbered editorial cue in its source | Reached | Verified | One, verified | Three exact citations |
| case-05 | Corroboration of a particular proposal requires proof of its substance | No faithful pointer-only rewrite | Unreached | Unreached | Unreached |

Both canonical answers passed final source-state checks. The author’s
reference and the selected unavailable footnote remained in their
original wording so their qualifications stayed intact. These
diagnostics leave #155's original input, scores and raw returns fixed.
The [diagnostic receipt](evidence/diagnostic-receipt.json) records every
original and canonical stop.

## One candidate rule

The new whole-question binding recognizes an explicit outgoing editorial
request with a descriptive dated memorandum scope. It binds author,
recipient, day, any stated year and literal subject. The eligible memo's
printed heading, dateline and subject must resolve exactly one source.
The existing pointer verifier still establishes the explicit editorial
reference, finds one eligible same-edition target, and verifies three
exact citations. The discovery algorithm, source policy and proof budgets
stayed fixed. The specific-footnote anchor and corroboration obligation
remain outside this selector.

| Comparison | Released | Candidate |
|---|---:|---:|
| Development exact positives | 0/3 | 3/3 |
| Development controls at their frozen stages | 5/12 | 12/12 |
| Fresh exact positives | 0/2 | 0/2 |
| Fresh claim-free controls | 2/2 | 2/2 |
| Fresh controls at their frozen stages | 1/2 | 1/2 |
| Unsupported claims and execution failures, both packets | 0 / 0 | 0 / 0 |

Development recovered the consumed descriptive-scope case and two
independently phrased synthetic positives. The twelve contrasts covered
author attribution, direction, ambiguity, polarity, extra conditions,
scope mismatch, and target eligibility. Every ranked passage pack
matched within the paired runs. All twelve original #154 answer contracts
matched the saved first results, including three exact answers and nine
withholds. All three earlier native memorandum contracts matched. The
four existing native link tests passed in each arm.

## Fresh recognition blockers

The reviewer had access to publisher sources and the canonical
projection. The implementer had the seal and case counts before
implementation. The successful development and preservation runs used
the archived candidate before the fresh packet was opened. The detached
scorer opened its key after both first outputs.

Both fresh positives stopped at `interpretation_unsupported`. A
post-score inspection of the existing matcher, without another reader
run, identified the first blocks.

- The first positive and its withdrawn-target repeat match the outer
  question and memo forms. The slot guard rejects the quoted subject.
- The second positive uses a two-sentence reference back to the memo.
  The whole-question binder has no scope form for that cross-sentence
  reference.
- The author-attribution control withheld at its expected stop. The
  withdrawal control also withheld, at recognition. Target
  verification was unreached on that control.

The fresh gate missed. No parser retuning followed the held results.
The candidate stays in draft. The [comparison receipt](evidence/first-comparison.json)
contains only stage outcomes and artifact hashes. The private packet,
keys and raw returns stay in workspace custody.
