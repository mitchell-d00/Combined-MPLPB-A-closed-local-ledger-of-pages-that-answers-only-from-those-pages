# Betty Note for Al — Horae-01

Last reviewed: 2026-11-30.

**Disposition.** The bounded native rule passes on synthetic records. Review is open on a separate draft PR. Baseline `35ea840cb0a711f4316991b3bc948a333641043c`, freeze `25b9a759356de558f0638763623668f371292454`, tested runtime `b38eca85858a5e4d516152008b7f21dff3baa463`. The scoped runtime ZIP has SHA-256 `5a9621eb52e630b358e274e3481a566f4ef3e458ac576a4ae70e19200271b942` and can be rebuilt from the tested commit. [Frozen protocol](PROTOCOL.md) · [Fixture and expected outcomes](freeze.json) · [Result and hashes](RESULT.json).

| Frozen case | Baseline | Candidate |
|---|---|---|
| `OPEN-01` What time does Riverside Museum open? | 09:00 | 09:00 |
| `OPEN-02` At what time does Riverside Museum open? | 09:00 | 09:00 |
| `WHEN-01` When can I enter? Opening time only | `documentary_assertion_not_established` | Recognized admission hours, `evidence_not_established`, zero claims |
| `WHEN-02` When can I enter? Explicit hours | `documentary_assertion_not_established` | Ticketed visitors, 10:00–16:00, exact citation |
| `WHEN-03` During which hours are visitors admitted? | `interpretation_unsupported` | Ticketed visitors, 10:00–16:00, exact citation |
| `WHEN-04` Can I enter without a ticket? | `interpretation_unsupported` | Recognized ticketless request, `evidence_not_established`, zero claims |
| `CONTROL-01` Unsupported phrasing | `interpretation_unsupported` | `interpretation_unsupported`, zero claims |

**First results.** Exact checks went from 3/7 to 7/7 across six distinct questions. Both opening claims and citation objects were identical across runs. Both admission answers cite “Ticketed visitors are admitted from 10:00 to 16:00.” The scorer checked exact source identity, projected coordinates, and the ticket condition. There were zero unsupported completions and zero execution failures. The 19 ordinary-question tests and 83 related tests passed. [Baseline contracts](baseline-first.json) · [Candidate contracts](candidate-first.json) · [Ordinary-question tests](candidate-native-tests.log) · [Related preservation tests](candidate-preservation.log).

**Rule and scope.** A recognized admission-window request requires a uniquely named eligible body and an explicit, standalone ticketed admission interval in that body. An opening-time field or a ticketed statement alone leaves ticketless entry unresolved. The three covered forms use the original question for eligibility. This comparison exercises specific synthetic wording and explicit 24-hour windows.

**Resume from a clean checkout.** Verify the freeze at this PR head and replay the exact tested source. The output path is new every time.

```sh
lab=evaluation/horae/01-admission-hours
(cd "$lab" && sha256sum -c FREEZE-SHA256SUMS && sha256sum -c FOCUSED-SHA256SUMS)
work=$(mktemp -d)
git archive --format=zip -o "$work/candidate-runtime.zip" b38eca85858a5e4d516152008b7f21dff3baa463 'mplpb_*' tests/__init__.py tests/test_ordinary_questions.py "$lab/replay.py" "$lab/freeze.json"
cp "$lab/candidate-runtime.zip.sha256" "$work/"
(cd "$work" && sha256sum -c candidate-runtime.zip.sha256 && python -m zipfile -e candidate-runtime.zip runtime)
(cd "$work/runtime" && PYTHONPATH=. python "$lab/replay.py" "$lab/freeze.json" "$work/replay.json" --require-match && python -m unittest tests.test_ordinary_questions)
```
