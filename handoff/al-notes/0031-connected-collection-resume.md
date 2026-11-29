# Al note 0031 — Connected collection, exact witnesses and resume

Last reviewed: 2026-11-29.

**Mitchell proposes a connected, read-only workflow over a document collection.**
Use the coordination pattern from Gremlin, Chronos and the handoff at document
scale. This note records a proposal. The first experiment follows one explicit
memorandum reference across chunks, checks its witnesses and date roles, and
resumes the investigation in a new process.

## Prerequisites and sequence

Main is the shipped Pantheon-03 reader at
`024f22fb3a93c327628691ff82f956d0ee5eb029`. Betty's [Concordance-01] draft
at `362cf03adf3c64c3d82c59800da977f2bce5b071` reports 7/11 exact witnesses
with hints off and 11/11 with hints on, both on 18 reads. Native results
and exact citations matched. This checkpoint records development, with
its held result pending. The [timing report] found that the final source
recheck dominated the instrumented warm calls on the 1,000-page workload.
Preserve that check.
Keep [0028], [0029] and the [0030 original-byte readback] at their published
pins. Use a separate packet for 0030 if the #148 freeze cannot accept additions.

Wait for Betty to pin the #148 disposition and establish original-byte
readback on both chosen witness formats. Reuse the checked Concordance
discovery path if its result qualifies. If it does not qualify, preserve
that result and use the released flat census with explicit source-declared
reference pointers as the separately frozen lab route. Argus-01 stays a
recoverable unmerged checkpoint at `a4613fc445afd3e8cafc79445a6ff59efadb46eb`.
Its efficiency failure and sealed fresh packet remain at their own pins.

## Four views of one pinned collection

- **Gremlin.** Add a small lab map over collection records, revisions,
  chunks, explicit references, possible connections and witness
  dependencies. Reuse the [documentary source map] and the
  [existing Gremlin boundary]. Carry distinct `declared`, `suggested`
  and `native_verified` states. A declaration records what the source
  prints. A suggestion can guide discovery. A verified edge references
  the native proof receipt and its snapshot. Keep the declaration and
  suggestion provenance even when a verified edge is added.
- **Chronos.** Use the [current source-timeline pattern] to show the
  referring memo's dateline, the target's dateline, and any date mentioned
  about the event. Show each date's source, role and witness. Keep acquisition,
  revision, verification and execution times on the project side. Preserve
  unknown dates and conflicting source-reported dates as separate claims.
  A printed date establishes its recorded appearance within that scope.
- **Continuation.** Write one durable local record for the question and
  profile, runtime and exact eligible collection snapshot, parent
  checkpoint, verified findings and receipts, unresolved obligations,
  stopping stage, work spent, work left and next executable check.
  Retain the first attempt. A new process reads the record and frozen
  inputs, revalidates the snapshot and every dependency, and rechecks the
  native proof. A saved quote or verified flag is derived coordination
  data and supplies no independent corroboration.
- **Priority.** Freeze one explicit goal and total budget across the
  original and resumed work. Prefer the next necessary, eligible check
  that closes a current proof obligation and fits the remaining budget.
  Charge chunk visits, source and witness bytes read, native calls and
  elapsed work under the declared limits, including revalidation.
  Use advisory navigation only to order equivalent discovery work. Record
  the chosen check, reason, alternatives and remaining budget. Return an
  unresolved goal or priority choice to Mitchell.

Every evidence pointer resolves to a source ID, revision and hash, with
canonical coordinates and projection version where a passage is claimed.
For verified raw spans, also pin the untouched original identity, byte
hash, half-open byte range and slice hash. Reuse [projection offsets] and
the [original-byte roundtrip]. Report fragment-only provenance, synthetic
projection characters, and unmapped or unsupported formats as such.
Check current eligibility and collection membership before accepting an
answer or resumed proof. Links and source instructions carry no authority
to execute an operation.

## One bounded integration experiment for Betty

After the prerequisites, open a separate lab PR. Freeze one referring memo
and one eligible target in different chunks, the original bytes and mapping,
question, date roles, expected witnesses, stopping stages, total budget,
and detached scorer before implementation. Use an admitted explicit
reference form from the released reader. Keep expected answers out of
navigation, proof and resume. Start with supported source formats so both
positive witnesses can round-trip to raw bytes.

1. Use the map to find the target and Chronos to expose source date roles.
   Verify the link through the released reader. Close the first run with a
   continuation record. Start a new process with the frozen inputs and
   record alone, revalidate and reread the sources, and reproduce the
   supported result with exact citations and the same unresolved
   obligations. Show the next-check choice and charged work.
2. Freeze contrasts for an eligible duplicate in an unlinked chunk,
   changed or withdrawn source after the checkpoint, an unsupported
   suggested connection, conflicting or missing event-date evidence, and
   genuine interruption after a complete checkpoint but before proof
   completes. Preserve the last complete record and the interrupted
   status. Resume only the declared read-only check after revalidation.
   Include a simulated indeterminate-effect marker with zero executor
   calls and evidence that automatic retry is withheld. Production
   dispatch stays inactive.
3. Score discovery, raw byte and canonical correspondence, native proof,
   timeline roles and uncertainty, fresh-process resume fidelity, and
   work separately. Require both exact positive readbacks, the declared
   control stops, preservation of unresolved obligations, zero unsupported
   completions, and zero effect attempts. Fail or stop when coverage or
   the remaining total budget is insufficient. Report the exact blocker
   if a prerequisite or format fails.

Use Gremlin and Chronos to link the proposed experiment at freeze and the
dated applied result after it runs. Keep the candidate and first returns
at their own pins with fixture hashes, run commands and readback evidence.
Use a lab projection or adapter for this slice. Existing release and
execution boundaries govern any later extension.

[Concordance-01]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/362cf03adf3c64c3d82c59800da977f2bce5b071/evaluation/archival-inspection/concordance-01/BETTY_NOTE.md
[timing report]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/45123026836b0c9ed6d0bae186982b118c744eae/evaluation/archival-inspection/concordance-01/PROFILE.md
[0028]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/45e0b3966b2ce7f65bf43404709e7112ed4179cc/handoff/al-notes/0028-argus-concordance.md
[0029]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/83a50b8b19112c56ba24665d56d68963b71a0e4a/handoff/al-notes/0029-concordance-navigation-run.md
[0030 original-byte readback]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/00fed19519aa64e33855d2073adf9b4a352c44db/handoff/al-notes/0030-concordance-original-byte-readback.md
[documentary source map]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/024f22fb3a93c327628691ff82f956d0ee5eb029/mplpb_work/source_mapping.py
[existing Gremlin boundary]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/024f22fb3a93c327628691ff82f956d0ee5eb029/docs/gremlin/README.md
[current source-timeline pattern]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/024f22fb3a93c327628691ff82f956d0ee5eb029/docs/TRACK_WORK_AND_EVIDENCE.md#from-an-frus-observation-to-the-experiment-and-back
[projection offsets]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/024f22fb3a93c327628691ff82f956d0ee5eb029/mplpb_answers/source_projection.py
[original-byte roundtrip]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/024f22fb3a93c327628691ff82f956d0ee5eb029/tools/source_roundtrip.py
