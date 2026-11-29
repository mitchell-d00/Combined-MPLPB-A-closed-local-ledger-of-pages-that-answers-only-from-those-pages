# Betty Note — native editorial pointer proof

Last reviewed: 2026-11-29.

The ordinary-language Document 113 question stops at
`interpretation_unsupported` with zero native proposals or rank calls.
The pointer and Document 114 heading are available as exact indexed
witnesses. The separate released rank reached the pointer only.
See the [trace](known-trace.json). The new [comparison](PROTOCOL.md)
freezes twelve cases and an unchanged ranking and budget. Baseline and
candidate testing remain pending on this checkpoint.

## Candidate checkpoint

The freeze is `c34bc956f7e27da54052e701eec2d24270ef44b1`. On
the full released comparison, all twelve requests withheld with
`interpretation_unsupported`. The two existing memo links and
their absent-target control produced their expected dispositions.
The four existing native link tests passed. The new candidate adds
a bounded native route and leaves ranking and budgets unchanged.

Use the frozen private archives and export Pantheon-01 from
`b48bae0313d76e83cc9cf8aa946cc7eca6453cb5` preserving its path under
`$DEPS`. From the extracted candidate and a new output directory:

```sh
p=evaluation/archival-inspection/editorial-pointer-01
d="$DEPS/evaluation/archival-inspection/pantheon-01"
PYTHONPATH=. python "$p/run.py" --packet "$PRIVATE/packets" --deps "$d" --scratch "$SCRATCH" --out "$OUT/candidate.json"
python "$p/score.py" "$PRIVATE/grade/key.json" "$OUT/baseline.json" "$OUT/candidate.json" "$OUT/score.json"
```

## Applied candidate disposition

Candidate `76542d4bdc96204ccb856c746a4a2dc248c815fa` passed the first
frozen run with three exact authentic answers and nine safe controls.
The three existing archival proof contracts and four native link tests
passed. The known case now verifies one editorial pointer to Document 114
with source, pointer and target citations. See [results](RESULTS.md) and
[receipt](evidence/receipt.json).

The editorial-pointer workspace custody directory contains
`freeze.tar.gz` and `first-returns.tar.gz`. Extract the frozen packet
and score against the retained first baseline and candidate returns to
reproduce the grade without rerunning any question. The released reader
and #153 stay on their original pins. This checkpoint is a draft review
candidate.

## Release gate checkpoint

Infrastructure, regression, and archive-first stopped on the protocol's
current-guide review-marker requirement at `e9645fb0`. The investigative
protocol was frozen before implementation. The inventory now registers it
as historical and hashes its exact bytes. The original historical result
also receives its recorded digest. The protocol, first results, and
native reader runtime retain their tested bytes. The separate transfer
comparison will receive a new freeze and disposition. #153 remains fixed.
