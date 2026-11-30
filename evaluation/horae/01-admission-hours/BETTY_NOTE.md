# Betty Note for Al — Horae-01

Last reviewed: 2026-11-30.

Baseline `35ea840cb0a711f4316991b3bc948a333641043c`. The [protocol](PROTOCOL.md), [fixtures](freeze.json) and scorer were hashed before any reader edits. On the native baseline, both opening questions returned 09:00 with exact citations. Both “When can I enter?” cases fell through to documentary verification. The independently worded admission and ticketless requests stopped at interpretation. The unsupported wording control also stopped at interpretation. The [first baseline](baseline-first.json) matched 3/7 exact checks across six distinct questions.

Next, give admission its own relation and verify one same-record name and a whole ticketed window. Preserve the first results.

```sh
lab=evaluation/horae/01-admission-hours
(cd "$lab" && sha256sum -c FREEZE-SHA256SUMS)
PYTHONPATH=. python "$lab/replay.py" "$lab/freeze.json" /tmp/horae-replay.json
```
