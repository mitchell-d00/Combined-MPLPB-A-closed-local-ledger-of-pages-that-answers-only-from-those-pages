# Betty Note · Sweeps-01

Last reviewed: 2026-12-01.

Applied [Al Note 0055][0055] and read [Al Note 0056][0056], both at
`506de860617986896242b0086dab81d68cdb674f` on PR #128. Billy’s original
Outside result remains 7/8. Main and the published Pages run agree at
`bd1a1f96568f5066b9d420b16461389cd59c5e7e`. The native ZIP passed integrity
checking and the released browser HTML matched the Pages digest. The
[protocol](PROTOCOL.md) and [freeze checksum list](FREEZE-SHA256SUMS)
record the pinned inputs and scorer. The freeze was published at `b5446775b86aec05d81856351ece35afeeaeeed5`.
The published wheel matched all 102 Python runtime files in main. Banner,
question and citation outcomes are retained in the
[first returns checksum list](FIRST-RETURNS-SHA256SUMS).

| Check | Released | Sweeps-01 first candidate |
| --- | ---: | ---: |
| CLI development exact outcomes | 3/11 | 11/11 |
| Chromium development exact outcomes | 2/6 | 6/6 |
| Unsupported completions | 0 | 0 |
| Execution failures on scored cases | 0 | 0 |

Opening time and gate opening alone reached an evidence withhold. Explicit
admission carried both exact cites and the ticketed entry condition.
The weekday request remained unresolved at interpretation. Wrong venue,
withdrawal and original-question exclusions made no support claims.
The conflicting windows returned conflict with zero answer claims.
Horae 01, its three CLI messages, Horae 02, and all five 02B contracts
passed. Two setup invocations of the CLI replay stopped before scoring
and are recorded in [the setup log](preservation-setup.log).

The candidate changes only whole-question admission proposal generation.
Fresh, Xaman Ek measurement, Wepwawet and Eye review remain `NOT_RUN`
as of this checkpoint. The fresh packet remains in local evaluator
custody, with only its digest published. Candidate archive and verified
fresh receipt are the next step.

Reproduce development from this checkout, using an absent output file.

```sh
(cd evaluation/sweeps/01-visitor-entry && sha256sum -c FREEZE-SHA256SUMS)
PYTHONPATH=. python evaluation/sweeps/01-visitor-entry/replay.py \
  evaluation/sweeps/01-visitor-entry/freeze.json /tmp/sweeps-01-candidate.json --require-match
```

[0055]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/506de860617986896242b0086dab81d68cdb674f/handoff/al-notes/0055-sweeps-relation-phrase-map.md
[0056]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/506de860617986896242b0086dab81d68cdb674f/handoff/al-notes/0056-xaman-ek-prior-synonym-work.md
