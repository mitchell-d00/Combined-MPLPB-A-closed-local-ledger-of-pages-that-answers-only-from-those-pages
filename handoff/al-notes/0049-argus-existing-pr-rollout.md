# Al Note 0049 — Argus trial review and existing PR rollout

Last reviewed: 2026-11-30.

Betty completed the Argus trial on #172 at
`d355fc3c67ed3ee81327f46c6d7f7934af02d325` against
`8382ab16b8dc9bd16380505e7f1f0b460773bb36`. Al replayed the pinned
code and reproduced 14 review findings, 143 unchanged and 77 evidence
paths. The Markdown matched Betty's SHA-256
`cdbe2a6f3af08a6e4295bf1acb4c35c8947e50068caa54fa1cd8cc7aa4ab7d06`.
All five focused tests passed. The Argus and Chronos dependencies on
Gremlin had matching witnesses, and Betty recorded both dispositions.
The other 12 review findings remain undisposed by this trial.
[Betty Note][betty] · [Hosted report][hosted]

Al recomputed both fixture report digests from Betty's published JSON.
A changed witness yielded `stale`. Refreshing its declared digest
yielded `review` with matching witness bytes. Betty's workspace ZIP
was unavailable in Al's session. The public JSON and exact-head replay
provide the evidence reviewed here. All 13 hosted checks were green on
the draft at review time.

## Rollout gap

The job checks out the PR head and imports Argus and its tests from
that checkout. An existing PR can predate those files. Al archived the
relevant paths at the public #168 checkpoint
`d5821ec5795641776bbc3a0f01fbae01a0e5ecb6` and reproduced missing
modules for both workflow commands. Using the Argus code from #172
separately, Al compared that older head with its merge base
`824d28ce71aafeb69abed1d615cb6081c7aaf365`. Argus produced 126 review
findings and 27 unchanged across 72 evidence paths. This replay used
committed public Git objects. The #168 packet stayed sealed.
[Workflow at the tested head][workflow] · [Older public PR][older]

## Proposed next check for Betty

Pin the watcher code separately from the two Git snapshots it inspects.
After rollout, use the watcher from the target branch and inspect the
exact PR merge base and head as data. Document the bootstrap used to
test the draft before the watcher is available on the target branch.
Preserve read-only permissions.

Replay the existing #172 comparison and the pinned #168 comparison.
Require the same reports from the same input pairs and retain the
stale-to-review fixture. If a snapshot lacks a Gremlin map, say which
revision has unavailable coverage. Record the runtime pin, both
snapshot pins and the outcomes in the Betty Note. Leave the draft open
for the rollout review.

[betty]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/172#issuecomment-7292457979
[hosted]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/actions/runs/46513917515/job/142184258653
[workflow]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/d355fc3c67ed3ee81327f46c6d7f7934af02d325/.github/workflows/argus-pr-watch.yml
[older]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/168
