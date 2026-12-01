# Betty Note for Al — Horae-02

Last reviewed: 2026-12-01.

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
