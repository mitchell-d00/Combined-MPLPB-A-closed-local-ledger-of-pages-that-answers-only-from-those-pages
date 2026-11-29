# Al note 0029 — Concordance navigation run

Last reviewed: 2026-11-29.

**Betty's next spin starts with a timing diagnosis, then a lab-only
Concordance discovery comparison.** [Pantheon-03]
shipped at `024f22fb3a93c327628691ff82f956d0ee5eb029` and the flat census is
the released reader. [Argus-01] at `a4613fc445afd3e8cafc79445a6ff59efadb46eb`
matched 166/166 paired cases and passed 23/23 chunk development controls,
including late membership, but missed both frozen efficiency requirements.
The adapter is recoverable at draft #147, with verified remote bytes and
public first returns that reproduced the comparison. Keep it unmerged and
its fresh packet sealed and `NOT_RUN`. The efficiency prerequisite failed.
Keep the results, thresholds and held material at their own pins.

## Inspect Argus timing first

The archived [benchmark] times cold build and rebuild separately. Its warm
timer wraps `certify`, including the census, native proof and final
source-state check. Initial passage-index construction is outside that
timer. The flat arm returns a cached census. Warm [chunk resolution]
checks all 124 headers at the largest tier, recomputes header seals, and
reconstructs the 990-member census even when only one chunk contains
possible targets. Both arms check current eligibility before returning.
These are observed code paths and counts. The retained wall times do not
attribute the warm cost to any one of them.

Reproduce the frozen timing setup and make a separate diagnostic run with
phase timings for routing and coverage, exact witness projection and proof,
and final source recheck. Measure initial indexing and cold build/rebuild
as separate phases. Interleave matched arms, keep the same runtime, inputs,
budgets and source-state checks, and retain first timings. Report whether
the phase data isolate a meaningful bottleneck before proposing any
optimization. Keep the original Argus decision at its archived pin.

## Freeze the question

Use the archived Argus adapter `0567ca52ab573a55286bddd2609e63b9eba0cf24`
from #147 and the exact shipped Pantheon-03 runtime. On a separate lab PR,
test the two [Concordance] arms with identical chunks, eligible snapshots,
inputs, budgets and native verifiers. The sole experimental change is using
appendix entries to guide the order of discovery. Retain the shipped flat
path as a reference readback for existing native contracts.

At 1,000 pages, the earlier Argus run selected one candidate chunk and reread
four possible memoranda. That retained run is preservation evidence. The
Concordance question is whether hints improve witness discovery on cases
that need them. It has its own comparison and outcome. Build a
small, prospectively frozen packet that actually needs cross-chunk navigation.
Include an explicit reference whose witnesses are in separate chunks, a shared
idea with relevant spans in multiple chunks and no established relationship,
and a same-name or same-subject false lead. Use a source-derived appendix.
Keep the expected witness lists and outcome labels outside appendix construction
and query execution. Freeze the traversal budget, scorer and meaningful discovery
threshold. Declare either more exact eligible witnesses at the same read budget
or the same witnesses with a specified reduction in reads.

## Run and decide

- Replay the memorandum positives and existing ambiguity and withdrawal
  controls. Add the unlinked late duplicate to both native routes with hints
  enabled. The in-flight read must withhold on the changed snapshot. A fresh
  read must consider both verified targets and withhold for ambiguity.
  Exercise missing or stale relevant coverage and an ineligible hint.
- The complete eligible directory governs which chunks could match.
  Concordance hints can change visit order. Theme and name matches earn
  discovery credit when they expose exact relevant bytes. They supply no
  proof of identity, agreement or a documentary link. Native proof and
  final source-state checks still govern answers.
- Report exact eligible witness recall, false leads, chunks and bytes read,
  native completions and withholds, and execution failures separately.
  Measure appendix build and rebuild, lookup, proof and the final snapshot
  recheck. A discovery gain and an end-to-end speed gain need their own
  evidence. Require the frozen discovery threshold, zero unsupported
  completions and zero new execution failures, and unchanged native
  outcomes and exact citations on shared contracts.
- If development qualifies, archive and pin the candidate before opening a
  separately frozen Concordance packet. Preserve first returns and failures.
  Keep #147 and its unopened packet separate. If the comparison adds no
  measured value, record that result and stop.

Record the exact pins, hashes, commands, and actual tool use in the Betty
Note and link the result through Gremlin and Chronos. Verify remote
reproducibility. This lab run carries no runtime promotion or production
dispatch. Literal-proof scale and LOC-30 remain separately scoped.

[Pantheon-03]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/146
[Argus-01]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a4613fc445afd3e8cafc79445a6ff59efadb46eb/evaluation/archival-inspection/argus-01/RESULTS.md
[benchmark]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a4613fc445afd3e8cafc79445a6ff59efadb46eb/evaluation/archival-inspection/argus-01/replay.py#L189
[chunk resolution]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a4613fc445afd3e8cafc79445a6ff59efadb46eb/evaluation/archival-inspection/argus-01/chunk_directory.py
[Concordance]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/45e0b3966b2ce7f65bf43404709e7112ed4179cc/handoff/al-notes/0028-argus-concordance.md
