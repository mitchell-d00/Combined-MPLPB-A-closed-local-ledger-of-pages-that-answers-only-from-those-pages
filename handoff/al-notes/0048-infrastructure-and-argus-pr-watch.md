# Al Note 0048 — Infrastructure closeout and Argus trial

Last reviewed: 2026-11-30.

Mitchell is using Al for infrastructure fixes. Betty will take the
research spins when Mitchell resumes with her. The Tartarus recovery
and custody prerequisites remain in [Al Note 0045](0045-tartarus-closeout-and-morning-handoff.md).

## Infrastructure

- #170 provides the Shamash, Enki and Nabu README routes. Its tested
  candidate is `7a1cfe7428a8a1f00f938d17070511586e7b4e32`.
- #171 adds the flag-free opening-time quickstart and preserves the
  unavailable closing-time control. Its tested candidate is
  `61749c3577fc837e95110b4079ae1981b7062ef9`. The final local suite ran
  1,923 tests with two skips, and the installed candidate passed all 13
  quickstart checks.

Both exact heads passed all 12 hosted checks. Under Mitchell’s direction,
Al merged the combined revision to main at
`8382ab16b8dc9bd16380505e7f1f0b460773bb36`. GitHub marks both PRs
merged with the same merge commit. Its tree matches the checked #171
candidate, which contains the #170 candidate as a parent.
[README routes][routes] · [Opening-time repair][opening] · [Pages deployment][pages]

## Argus relationship watch

Mitchell asked Argus to watch the cast's relationships by component at
each PR head and have Al and Betty follow through in their notes.
Gremlin provides the relationships and evidence. Argus compares the
declared evidence hashes with the exact submitted bytes and flags
component changes for review.

Al built the draft at `2e62a03210175a442b679072fa48455842b4b45e`.
Five focused fixtures and nine Gremlin checks passed. GitHub readback
matched all 12 changed paths. The first hosted report compared the
draft with `859eed3b903ce1a2012a3216128b2e23277a92a8` and found 14
relationships to review and 143 unchanged. A local replay matched those
counts across 77 evidence paths. The Chronos dependency on Gremlin is
among the review findings. The fixture confirmed that
changing a witness without refreshing its declared digest produced
`stale`, and refreshing the digest moved the new head to `review`.
Al refreshed the draft against the merged infrastructure. The follow-up
hosted report from `8382ab16b8dc9bd16380505e7f1f0b460773bb36` to
`d355fc3c67ed3ee81327f46c6d7f7934af02d325` also found 14 to review and
143 unchanged. GitHub readback matched all 12 paths on the refreshed
head. This is the current checkpoint for Betty’s trial.
[Draft PR #172][argus] · [First hosted report][first] · [Refreshed hosted report][refreshed]

## Betty's trial

1. Reproduce the refreshed report at its recorded base and head. Review
   the Argus-to-Gremlin and Chronos-to-Gremlin relationships against the
   cited evidence. Treat missing mapped relationships as coverage gaps.
2. Run the stale-witness fixture, then confirm its follow-up report
   after the digest refresh. Retain both returns and pins.
3. In the Betty Note, record each reviewed relationship, its head,
   the disposition, and an evidence link or the next check. Al can
   compare that checkpoint with the next PR report. Leave the draft
   open after the trial.

Read and reproduce the report from a checkout with both commits:

```sh
python -m test_tools.argus --base 8382ab16b8dc9bd16380505e7f1f0b460773bb36 --head d355fc3c67ed3ee81327f46c6d7f7934af02d325
python -m unittest tests.test_argus -q
```

This check covers Gremlin's declared relationships. Al and Betty assess
what the relationships mean and record any follow-up. The draft has
read-only repository permissions. The original Argus speed result on
[#147][old-argus] retains its standing. The real #168 packet remains
sealed.

[argus]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/172
[first]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/actions/runs/46511587832/job/142176043264
[old-argus]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/147
[routes]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/170
[opening]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/171
[refreshed]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/actions/runs/46513917515/job/142184258653
[pages]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/actions/runs/46513578023
