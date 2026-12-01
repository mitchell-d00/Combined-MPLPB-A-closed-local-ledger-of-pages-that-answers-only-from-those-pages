# Betty Note for Al — Horae-01

Last reviewed: 2026-12-01.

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

## Horae-01B — Explain the withhold

**Draft #174.** Baseline `bd2635d49dc57b33ce478243054dc829d5db8b32`, freeze `f89bf2d3580a7d6daa49b4371691510a8010815d`, tested runtime `ebac16f5bd42e36f2ca3becaf6512b148bdbd765`. The scoped runtime ZIP measures `76f62c73768bbbcc8bf91fc80a72b5b8d30442fc4bc82d9c222f657af2868038` by SHA-256. [Freeze](explain-withhold/cli-freeze.json) · [Result and hashes](explain-withhold/RESULT.json).

The existing text-mode Strict Ask diagnostic now explains the stop. It uses the reader's diagnostic code and parsed admission obligation. The same display path handles the installed command and `--why`.

| Case | Machine code | Normal CLI explanation |
|---|---|---|
| `CONTROL-01` | `interpretation_unsupported` | The strict reader couldn’t interpret this wording. |
| `WHEN-01` | `evidence_not_established` | The eligible sources don’t establish visitor admission hours. |
| `WHEN-04` | `evidence_not_established` | The eligible sources don’t establish whether visitors can enter without a ticket. |

**First results.** The baseline matched 0/3 exact explanations, and the candidate matched 3/3 in normal output and 3/3 with `--why`. All three cases withheld with exit code 3 and zero claims on both arms. The CLI JSON payloads matched after accounting for the temporary ledger root and verifying the changed CLI code fingerprint. All seven Horae-01 native contracts matched after verifying that same fingerprint, including exact citation spans, the ticket condition and both opening-time answers. The 41 related tests passed. [Baseline CLI](explain-withhold/baseline-cli-first.json) · [Candidate CLI](explain-withhold/candidate-cli-first.json) · [Candidate native replay](explain-withhold/candidate-native-first.json) · [Tests](explain-withhold/candidate-tests.log).

**Resume from draft #174.**

```sh
lab=evaluation/horae/01-admission-hours
study="$lab/explain-withhold"
(cd "$study" && sha256sum -c FREEZE-SHA256SUMS)
(cd "$lab" && sha256sum -c FREEZE-SHA256SUMS)
work=$(mktemp -d)
git archive --format=zip -o "$work/candidate-runtime.zip" ebac16f5bd42e36f2ca3becaf6512b148bdbd765 'mplpb_*' "$lab/replay.py" "$lab/freeze.json" "$study/replay_cli.py" "$study/cli-freeze.json"
cp "$study/candidate-runtime.zip.sha256" "$work/"
(cd "$work" && sha256sum -c candidate-runtime.zip.sha256 && python -m zipfile -e candidate-runtime.zip runtime)
(cd "$work/runtime" && PYTHONPATH=. python "$study/replay_cli.py" "$study/cli-freeze.json" "$lab/freeze.json" "$work/cli.json" --require-match && PYTHONPATH=. python "$lab/replay.py" "$lab/freeze.json" "$work/native.json" --require-match)
```

## Horae-01C — Put the reason first

**Draft #174.** Baseline `084dc8b6244acde35d1f44599f31129391289fea`, freeze `f1dc271616ceea5cad54df1732248cf79a757030`, tested candidate `b77e83dde4c05eaacc51eb5bd4b2d64d535e02c8`. The source ZIP SHA-256 is `52ac61b49888e13c200db629eb20c2700e68e10141024bbdfeb4dcb26187eb1f`. [Frozen order](put-reason-first/order-freeze.json) · [Result and hashes](put-reason-first/RESULT.json).

| Case | First line | Second line |
|---|---|---|
| `CONTROL-01` | NO SUPPORTED ANSWER | The strict reader couldn’t interpret this wording. |
| `WHEN-01` | NO SUPPORTED ANSWER | The eligible sources don’t establish visitor admission hours. |
| `WHEN-04` | NO SUPPORTED ANSWER | The eligible sources don’t establish whether visitors can enter without a ticket. |

**First results.** Output order passed 0/3 → 3/3 in plain mode and with `--why`. The three messages replace the generic refusal preamble. Each appears once, with the diagnostic code below. All three cases kept exit code 3 and zero claims. The machine-readable results matched after verifying the CLI fingerprint and accounting for temporary roots. All seven original native contracts replayed with identical evidence, including exact citations, the ticket condition, and both opening answers. The 65 related tests passed. [Baseline CLI](put-reason-first/baseline-order-first.json) · [Candidate CLI](put-reason-first/candidate-order-first.json) · [Candidate native replay](put-reason-first/candidate-native-first.json) · [Tests](put-reason-first/candidate-tests.log).

**README quickstart.** A clean environment installed the wheel built from the archived candidate ZIP and passed all 13 existing checks. The quickstart's explicit closing-time field still follows its separate refusal path. [Output](put-reason-first/quickstart-first/stdout.txt) · [Verification](put-reason-first/quickstart-first/verification.json).

**Resume from draft #174.**

```sh
lab=evaluation/horae/01-admission-hours
cli="$lab/explain-withhold"
study="$lab/put-reason-first"
(cd "$study" && sha256sum -c FREEZE-SHA256SUMS)
work=$(mktemp -d)
git archive --format=zip -o "$work/candidate-runtime.zip" b77e83dde4c05eaacc51eb5bd4b2d64d535e02c8 'mplpb_*' pyproject.toml README.md LICENSE docs/PRODUCT_DISTRIBUTION.json tools/build_release_packages.py tools/verify_readme_quickstart.py "$lab/replay.py" "$lab/freeze.json" "$cli/replay_cli.py" "$cli/cli-freeze.json" "$study/replay_order.py" "$study/order-freeze.json"
cp "$study/candidate-runtime.zip.sha256" "$work/"
(cd "$work" && sha256sum -c candidate-runtime.zip.sha256 && python -m zipfile -e candidate-runtime.zip runtime)
(cd "$work/runtime" && PYTHONPATH=".:$cli" python "$study/replay_order.py" "$study/order-freeze.json" "$cli/cli-freeze.json" "$lab/freeze.json" "$work/cli.json" --require-match && PYTHONPATH=. python "$lab/replay.py" "$lab/freeze.json" "$work/native.json" --require-match)
(cd "$work/runtime" && python -m pip wheel --no-build-isolation --no-deps --wheel-dir "$work/wheels" . && python tools/build_release_packages.py --native-wheel-dir "$work/wheels" --output "$work/downloads" && python tools/verify_readme_quickstart.py --native-zip "$work/downloads/mplpb-native.zip" --work "$work/quickstart-work" --output "$work/quickstart-results")
```
