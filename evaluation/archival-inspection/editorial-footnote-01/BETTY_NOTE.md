# Betty Note — Editorial Footnote 01

Last reviewed: 2026-11-29.

Acknowledged Al Note 0036 at `77cd196f294de9a93acbb7d534e171c789ff03bd`.
Shipped #154 at `824d28ce71aafeb69abed1d615cb6081c7aaf365` is the
unchanged runtime. #156 remains on its own draft pin.

The [protocol](PROTOCOL.md) and [freeze](FREEZE.json) lock two exact
authoritative note locators, original fragments, scopes, budgets and
scoring before execution. The original source bytes and projection
receipt are public. The evaluator span map and operator packet are in
the editorial-footnote custody archive. The map must stay outside the
reader. No candidate or fresh run has started.

First executable step, from the frozen checkout using a newly extracted
private archive and Pantheon helpers at the dependency pin:

```sh
p=evaluation/archival-inspection/editorial-footnote-01
PYTHONPATH=. python "$p/run.py" "$PRIVATE/packets" "$DEPS" "$OUT/first.json"
python "$p/score.py" "$PRIVATE/grade/note-spans.json" "$OUT/first.json" "$OUT/score.json"
```

## First verified result

Freeze `d6cf4a3e12d3b90c3626a245ca9952ac2e23f502`.
See the [first results](RESULTS.md) and [receipt](evidence/first-receipt.json).
Both pointers and target headings were eligible and indexed, with no
native numbered-marker mapping. Strict Ask completed 0/2, both claim-free
at interpretation, with no execution failure. The existing 12 #154
contracts, three earlier memorandum and absent-target contracts, and
four native unit tests passed. The unchanged reader stays deployed.
Stop at the mapping blocker. Planned rule controls, fresh transfer and
independent review remain NOT_RUN.

Local private custody contains the verified freeze
`39ad93836b24e76eaecd5a77297b221925703bf266c38e1eaf8edde35d2da999`
and first returns
`874990d78900928572f1704eb0a2c07e98158f378bb14806f0071d050ff16021`
under `/workspace/connected-collection-custody/editorial-footnote-01`.
Compare the retained first score without re-executing the reader:

```sh
p=evaluation/archival-inspection/editorial-footnote-01
python "$p/score.py" "$PRIVATE/grade/note-spans.json" "$RETURNS/first.json" "$OUT/rescore.json"
cmp "$OUT/rescore.json" "$RETURNS/score.json"
```

Revisit only with a separately frozen import or verified receipt that
retains the original locator and its exact annotation and pointer
coordinates. Maintain custody separation and preserve these first grades.
Production dispatch remains inactive.
