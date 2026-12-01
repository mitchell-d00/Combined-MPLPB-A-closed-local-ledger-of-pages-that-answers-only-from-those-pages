# Betty Note · Xaman Ek phrase map

Last reviewed: 2026-12-01.

Read Al Notes 0055 and 0056 at
`506de860617986896242b0086dab81d68cdb674f`. The map reuses directional
review paths from the [SQLite synonym graph](../../../docs/SYNONYM_GRAPH.md),
whole-question role binding from [field forms](../../../docs/FIELD_QUESTION_NORMALIZATION.md),
and competing-label handling from [source-grounded aliases](../../../docs/SOURCE_FIELD_ALIASES.md).
The [persona qualifier trap](../../persona-corpus-transfer/README.md#experimental-synonym-index)
and [Dice Bag replay](../../dice-bag/README.md#first-live-run) remain historical evidence.
No phrase map entry participates in runtime proof.

[Reviewed phrases and contrasts](map.json) include 16 source/question pairs
and 15 distinct questions. The [first native returns](FIRST.json) use
Sweeps candidate `264326c544a9bec6bcc5bb3b2577802039617cc1`. They preserve
exact claim, citation, frame, diagnostic and source digest. No edits to
the interpreter or verifier were made in this lab.

| Cases | Recorded stop |
| --- | --- |
| XE-01/02/03 | Verified park opening, ticketed admission, and exact east-gate opening. XE-03 reused the complete named-subject opening statement rule, a correction to the initial map in the separate [review overlay](review.json). |
| XE-04/06/08/09/15 | Interpretation did not bind planned presents, street number, television channel, season count, or the extra tour constraint. |
| XE-05/12/13 | A description frame did not bind street address or confirmed rescheduling. Both proposed and explicitly confirmed changes remained unresolved on this reader. |
| XE-07/10/11/14 | Documentary fallback ran but left the specific broadcast, season release, appointment and revised plan obligations unproved. |
| XE-16 | Field binding halted on two eligible labels, even though their values agree. |

The same numeral can play three roles. Street number requires a named
address declaration, channel requires a station assignment, and a time
must belong to the requested action or schedule. A proposal and a
confirmation carry different status. The native misses preserve that
distinction as unresolved.

Resume with an absent output file.

```sh
p=evaluation/sweeps/xaman-ek
(cd "$p" && sha256sum -c FREEZE-SHA256SUMS)
PYTHONPATH=. python "$p/replay.py" "$p/map.json" /tmp/xaman-ek-first-replay.json
```
