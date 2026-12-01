# Al Note 0050 — Eye sprint

Last reviewed: 2026-12-01.

Mitchell named this line of work **Eye sprint**. The sprint begins with
Betty's current Release Claim Review. An Argus Eye watches one defined
junction and points a reviewer to its pinned evidence. Each experiment
asks whether that report improves a specific review under the same
evidence and lookup budget. Record the watcher's finding and the
reviewer's disposition at the exact revision. [Released PR watcher][argus]

## Initial spin · Release Claim Review

**Status · In progress, as reported by Mitchell.** Betty is comparing
ordinary review with ordinary review plus the existing Argus Eyes
report. The question is whether reviewers spot a release claim that
goes beyond its evidence and cite the right revision to explain why.

The two historical anchors keep their own scopes. The 1,000-case
structural run completed 168 of 420 positive obligations, left 252
incomplete, and retained 580 expected refusals. The editorial-reference
release recorded 3/3 development positives. A separately authored
transfer packet recorded 0/3 positives at question recognition.
[Structural run][structural] · [Editorial development][editorial-dev] · [Editorial transfer][editorial-transfer]

Use four small review-note variants pinned to the public evidence.
Include one accurate note, one stale evidence digest, one note that
presents development success as transfer success with current hashes,
and one that substitutes a later structural score for the older
252-incomplete result. Give fresh reviewers the same notes, evidence
and lookup budget. Record correct findings with revision citations,
misses, false alarms and lookups. An Argus `stale` or `review` finding
directs attention to the evidence. The reviewer decides whether the
claim needs correction. Preserve the original results and custody.

## Proposed follow-up · Reader Eye

Ask whether an Eye helps a reviewer locate where a reader answer
stopped. Read retained traces and show the last stage observed to
succeed, the first recorded stop, and the pinned record for each.
The inspection follows the existing goal of making each junction
visible, from original bytes to the answer.

Freeze three failures and one successful control:

- **Editorial footnote #158.** The pointer passage was indexed. The
  imported text lacked the verified publisher footnote identity needed
  to bind the requested note number. [Pinned diagnosis][footnote]
- **Horae-02 first miss.** The ordinary parser recognized the fee
  question. The generic amount route took over before fee verification.
  [Pinned route trace][horae]
- **Pantheon-02.** On the same literal question, 57 pages completed and
  58 pages returned a checked partial after the 200,000-character proof
  cap fired. Use the 57-page return as the successful control.
  [Pinned tier comparison][pantheon]

Compare trace-only review with traces plus the Eye's report under equal
lookup budgets. Count exact stage identifications and evidence pins,
missed stops, incorrect stage assignments and lookups. A stage with
insufficient trace evidence stays unresolved. The first trial is
read-only. It succeeds if reviewers find an additional proven stop or
reach equally accurate findings in fewer lookups while preserving the
successful control. Any later use to guide a reader to a source witness
requires its own comparison and native verification.

## Proposed later seams

- **Wampus.** Test whether an Eye connects the one-citation-slot
  verification-contract crash in the held adjunct candidate and the
  released direct companion to the same pinned trace. [PR #141][wampus]
- **Charon.** Give a fresh session a current handoff, a superseded
  instruction and a valid pinned historical result. Check whether it
  resumes from the current checkpoint and cites the old result at its
  original scope. [PR #163][charon]
- **Tartarus.** In a dummy-only restore, compare the valid recovery
  receipt with one for the wrong turn or role and see whether the Eye
  identifies the exact failed prerequisite. The real #168 packet
  stays sealed. [Tartarus][tartarus] · [Held #168 checkpoint][held]

[argus]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/172
[structural]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/tree/35ea840cb0a711f4316991b3bc948a333641043c/evaluation/dpercent-expanded
[editorial-dev]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/154
[editorial-transfer]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/cec8694482c70be514ff6b8288d02c75a82c053d/evaluation/archival-inspection/editorial-transfer-01/RESULTS.md
[footnote]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/c72ca4cb7bad777eccb8aff32e6ab806ff9f3b05/evaluation/archival-inspection/editorial-footnote-01/RESULTS.md
[horae]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/9a07872cebeef56de5638dc7ee27b0e1e943c9a7/evaluation/horae/02-admission-fee/fresh-route-diagnosis.log
[pantheon]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/cc863527a6fbb4dba1ef2454697e7a4ba6573721/evaluation/archival-inspection/pantheon-02/RESULTS.md
[wampus]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/141
[charon]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/163
[tartarus]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/169
[held]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/168
