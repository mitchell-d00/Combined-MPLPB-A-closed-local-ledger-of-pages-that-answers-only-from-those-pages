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
