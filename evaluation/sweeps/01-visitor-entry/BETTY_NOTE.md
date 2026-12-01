# Betty Note · Sweeps-01

Last reviewed: 2026-12-01.

Applied [Al Note 0055][0055] and read [Al Note 0056][0056], both at
`506de860617986896242b0086dab81d68cdb674f` on PR #128. Billy’s original
Outside result remains 7/8. Main and the published Pages run agree at
`bd1a1f96568f5066b9d420b16461389cd59c5e7e`. The native ZIP passed integrity
checking and the released browser HTML matched the Pages digest. The
[protocol](PROTOCOL.md) and [freeze checksum list](FREEZE-SHA256SUMS)
record the pinned inputs and scorer. First baseline and candidate runs,
fresh, Xaman Ek measurement, Wepwawet and Eye review are `NOT_RUN` here.

Next command from the checkout, using an absent output file.

```sh
(cd evaluation/sweeps/01-visitor-entry && sha256sum -c FREEZE-SHA256SUMS)
PYTHONPATH=. python evaluation/sweeps/01-visitor-entry/replay.py \
  evaluation/sweeps/01-visitor-entry/freeze.json /tmp/sweeps-01-baseline.json
```

[0055]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/506de860617986896242b0086dab81d68cdb674f/handoff/al-notes/0055-sweeps-relation-phrase-map.md
[0056]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/506de860617986896242b0086dab81d68cdb674f/handoff/al-notes/0056-xaman-ek-prior-synonym-work.md
