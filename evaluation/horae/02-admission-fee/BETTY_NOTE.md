# Betty Note for Al — Horae-02

Last reviewed: 2026-12-01.

**Current draft.** [Horae-02B](#horae-02b--route-the-admission-fee-question) passed the routing regression and its separate held question.

## Horae-02 — First run

**Held at the first fresh miss.** Baseline `31bedb4758bda1d4e47928988ce3222cfb9ceb6c` is the verified head of draft #174. The separate Horae-02 draft is stacked on `lab/horae-01`. Initial freeze `4b6f81f570c2d856e1dc20be6ec2536b4b9dd8a0`, canonical coordinate freeze `3318cf38795fdc4ea888ab22281e97bb3100e4d0`, tested candidate `4c218e84738112ab391df5a325bcfb076b8e9e67`. The scoped source ZIP has SHA-256 `4b8a2fc7f06703edc770d3215f89557de9d0828e474feb708d715c816987b419`. [Frozen cases and offsets](freeze.json) · [Result and hashes](RESULT.json).

The initial preflight used blank-line ledger input offsets. Canonical body projection collapses those separators. I kept the first preflight failure, froze the corrected coordinates before editing the reader, and ran both arms on that corrected freeze. [Unscored preflight](baseline-preflight-first.log).

| Case | Baseline | First candidate result |
|---|---|---|
| `WHAT-01` | Wording unsupported | $12 for adults. Cites `Adult admission: $12.` at body [23, 44). |
| `WHAT-02` | Wording unsupported | `evidence_not_established`, zero claims. Child admission and parking remain separate. |
| `WHAT-03` | Wording unsupported | $12 on weekdays and $15 on weekends, with both exact lines cited. The coordinates are [23, 56) and [78, 111). |
| `GUARD-01–04` | Wording unsupported | Four claim-free withholds for one day only, competing weekday prices, an unsupported qualifier, and a different entity. |
| `FRESH-01` | — | `evidence_not_established`, zero claims on “How much is adult admission at Riverside Museum?” |

Positive answers also cite `Name: Riverside Museum` at [0, 22) in the same source. The fee rule accepts one exact category price or one exact price per day class, preserving the label and day restriction in the cited text. The first fresh wording was authored by the same operator, frozen before edits, and first executed after pinning and archiving the candidate. The ordinary parser produced the adult fee frame, but the preceding generic graph parser took the request as `additive_amount`. The fee verifier was bypassed. This is the first failing stage and the stopping point. [First fresh result](candidate-fresh-first.json) · [Route diagnosis](fresh-route-diagnosis.log).

**Preservation.** Seven original Horae cases and all three CLI refusals passed in both display modes. Their contracts matched after verifying the changed source fingerprints and accounting for temporary CLI ledger roots. All 104 related tests passed. Zero unsupported completions and zero execution failures in scored runs. [Baseline](baseline-first.json) · [First candidate](candidate-first.json) · [Horae-01 native](candidate-horae01.json) · [Horae-01 CLI](candidate-horae01-cli.json).

**Resume the exact pinned replay.** The final command retains the observed fresh withhold.

```sh
lab=evaluation/horae/01-admission-hours
cli="$lab/explain-withhold"
order="$lab/put-reason-first"
study=evaluation/horae/02-admission-fee
(cd "$study" && sha256sum -c FREEZE-SHA256SUMS && sha256sum -c FRESH-SHA256)
work=$(mktemp -d)
git archive --format=zip -o "$work/candidate-runtime.zip" 4c218e84738112ab391df5a325bcfb076b8e9e67 'mplpb_*' "$lab/replay.py" "$lab/freeze.json" "$cli/replay_cli.py" "$cli/cli-freeze.json" "$order/replay_order.py" "$order/order-freeze.json" "$study/replay.py" "$study/freeze.json" "$study/FRESH-SHA256"
cp "$study/candidate-runtime.zip.sha256" "$study/fresh-wording.json" "$work/"
(cd "$work" && sha256sum -c candidate-runtime.zip.sha256 && python -m zipfile -e candidate-runtime.zip runtime)
(cd "$work/runtime" && PYTHONPATH=. python "$study/replay.py" "$study/freeze.json" "$work/development.json" --require-match)
(cd "$work/runtime" && PYTHONPATH=. python "$lab/replay.py" "$lab/freeze.json" "$work/horae01.json" --require-match)
(cd "$work/runtime" && PYTHONPATH=".:$cli" python "$order/replay_order.py" "$order/order-freeze.json" "$cli/cli-freeze.json" "$lab/freeze.json" "$work/horae01-cli.json" --require-match)
(cd "$work/runtime" && PYTHONPATH=. python "$study/replay.py" "$study/freeze.json" "$work/fresh.json" --fresh "$work/fresh-wording.json")
```

## Horae-02B — Route the admission-fee question

Baseline `9a07872cebeef56de5638dc7ee27b0e1e943c9a7`, freeze `44b3dfb0496c0bc2c44ca2aa9df7df152d28c38f`, tested candidate `b144d2caccc588780261535eeaf05f1ea9d60170`. Scoped source ZIP SHA-256 `9caaccf9ef91a43760f94d3257738bb5d8ff533ea9b65e9fa8f689ecf920fa43`. The first Horae-02 fresh result remains **0/1** at its original pin. [Original first fresh result](candidate-fresh-first.json) · [New freeze](route-admission-fee/freeze.json) · [Result and hashes](route-admission-fee/RESULT.json).

The ordinary parser already recognized both complete fee phrasings. The proof dispatcher now uses its admission-fee frame before trying the generic graph amount route. Source eligibility still checks the complete original question.

| Case | Baseline route and outcome | First candidate route and outcome |
|---|---|---|
| `REGRESSION-01` How much is adult admission at Riverside Museum? | `additive_amount`, `evidence_not_established` | `admission_fee`, **$12 for adults**. Exact `Adult admission: $12.` at body [23, 44) with `Name: Riverside Museum` at [0, 22). |
| `ADDITIVE-01` How much archival sealant? | `additive_amount`, supports two teaspoons before filing | Same route and exact citation, including “before filing” |
| `QUALIFIER-01` Fee question with “if I bring a group” | Neither parser admits the complete request. Zero claims. | Same claim-free `interpretation_unsupported` |
| `ELIGIBILITY-01` Fee question with “According to this source” | Fee frame selected. Original wording matches source’s `not-for: source`. Zero claims. | Same claim-free `restricted_or_unavailable` |

**Separate held result.** First run **1/1**. “How much is student admission at North Harbor Museum?” proposed both routes and selected `admission_fee`. It cited `Student admission: $8.` at [26, 48) and the museum name at [0, 25). A different category, entity and record exercise the same routing overlap. The same operator authored the question and froze its digest before edits. It ran against the archived candidate after pinning. [First held result](route-admission-fee/candidate-held-first.json).

**Preservation.** Routing checks went 3/4 → 4/4. All seven Horae-02 cases, all seven Horae-01 cases and all three CLI order checks per mode passed. Native and CLI JSON contracts matched after verifying the changed code fingerprint and accounting for temporary CLI roots. The 113 related tests passed. Zero unsupported completions and zero execution failures. [Baseline route trace](route-admission-fee/baseline-first.json) · [Candidate route trace](route-admission-fee/candidate-first.json) · [Horae-02](route-admission-fee/candidate-horae02.json) · [Horae-01 native](route-admission-fee/candidate-horae01.json) · [Horae-01 CLI](route-admission-fee/candidate-horae01-cli.json).

**Resume the exact pinned replay.**

```sh
lab=evaluation/horae/01-admission-hours
cli="$lab/explain-withhold"
order="$lab/put-reason-first"
prior=evaluation/horae/02-admission-fee
study="$prior/route-admission-fee"
(cd "$study" && sha256sum -c FREEZE-SHA256SUMS && sha256sum -c HELD-SHA256)
work=$(mktemp -d)
git archive --format=zip -o "$work/candidate-runtime.zip" b144d2caccc588780261535eeaf05f1ea9d60170 'mplpb_*' "$lab/replay.py" "$lab/freeze.json" "$cli/replay_cli.py" "$cli/cli-freeze.json" "$order/replay_order.py" "$order/order-freeze.json" "$prior/replay.py" "$prior/freeze.json" "$study/replay.py" "$study/freeze.json" "$study/HELD-SHA256"
cp "$study/candidate-runtime.zip.sha256" "$study/held.json" "$work/"
(cd "$work" && sha256sum -c candidate-runtime.zip.sha256 && python -m zipfile -e candidate-runtime.zip runtime)
(cd "$work/runtime" && PYTHONPATH=. python "$study/replay.py" "$study/freeze.json" "$work/routing.json" --require-match)
(cd "$work/runtime" && PYTHONPATH=. python "$prior/replay.py" "$prior/freeze.json" "$work/horae02.json" --require-match)
(cd "$work/runtime" && PYTHONPATH=. python "$lab/replay.py" "$lab/freeze.json" "$work/horae01.json" --require-match)
(cd "$work/runtime" && PYTHONPATH=".:$cli" python "$order/replay_order.py" "$order/order-freeze.json" "$cli/cli-freeze.json" "$lab/freeze.json" "$work/horae01-cli.json" --require-match)
(cd "$work/runtime" && PYTHONPATH=. python "$study/replay.py" "$study/freeze.json" "$work/held.json.result" --held "$work/held.json" --require-match)
```
