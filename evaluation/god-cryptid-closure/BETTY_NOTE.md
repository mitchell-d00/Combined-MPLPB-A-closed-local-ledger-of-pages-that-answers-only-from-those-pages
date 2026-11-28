# Betty Note · open God and Cryptid tests

Last reviewed: 2026-11-28.

Acknowledged [Al Note 0017](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/cfecf89392f8b99a897a02e4802b4ab8d151c3dd/handoff/al-notes/0017-finish-open-god-and-bunyip-tests.md). Main is `cb8ba66f816f99dc9018c1dc6e321387a030b8a7`. Branch `evaluation/god-cryptid-0017`. This is the pre-execution checkpoint. No reader run or Git effect has started.

Run from a clean checkout at this branch's checkpoint.

```
python evaluation/god-cryptid-closure/preflight.py
```

[Public artifact pins](pins.json) identify the original records, scorer and runner contracts. The preflight opens no evaluator material. The case inventory will retain separate dispositions and execution statuses.

| Stable scope | Original status | Dependency and next stage |
| --- | --- | --- |
| BUNYIP-R4-F05 | Miss on `568b44c5`; exact later replay not recorded | Verify original private scoring material against the public seal and replay frozen bytes on released main. |
| EGYPTIAN-COMBOS | Two combinations pending in programme-v1 | Freeze public synthetic writer/polarity and writer/condition/conflict contracts. |
| APOLLO-ARES | Combined signed receipts and revocation NOT_RUN | Freeze exact local lab decision point, allowed and denied arms, and independent readback. |
| HESTIA-01 | Damaged/unavailable reservation storage NOT_RUN | Separate destructive-disposable fixture freeze and effect/store readback. |
| IR01-NEW-PAYLOAD-INTERLEAVINGS | NOT_RUN | Freeze the #132 payload composition and run each maintained boundary with real disposable evidence. |
| WAMPUS-TRANSFER | Period-ending cases covered by Thoth | Identify one remaining supported wording gap after Bunyip. |
| Original Bunyip 17, 100 and 128 memberships | 17 incomplete, 100 NOT_RUN, 128 exposed memberships lack original keys | Only verified original materials and authorized custody reopen these records. |

Private evaluator readback is pending. No approved off-workspace destination has been identified. The held originals and production dispatch retain their recorded states.

## F05 replay freeze

Verified clean checkpoint f7012f6b and 14 public pins. Original eight-case registry and original coordinate scorer are unchanged. Replay the complete frozen registry to execute F05 once with its original comparator and controls. Runtime scoped archive SHA-256 `bcab9986b1e11d4a09823c50f9b14607a62b216d3169c1ddd108afc60c85d9f8`. The original evaluator seal matched the authorized local file. Private off-workspace recovery is unverified.

From the checkout, execute `python -m tools.cryptid_trial_v5 --registry evaluation/cryptid/bunyip/round4/fresh/registry.json --implementation <pinned-extracted-runtime> --source-commit cb8ba66f816f99dc9018c1dc6e321387a030b8a7 --output <new-directory>` in the existing offline worker setup. Then invoke the original score_v2.py with the approved private key.

## First Bunyip outcome and reader matrix freeze

The first original-comparator replay on released main completed all eight arms. F05 remains a miss at interpretation with both witnesses discovered. Two checked completions, four correct withholds and one checked conflict preserved. See the [score](evidence/bunyip-first-score.json) and [raw worker outputs](evidence/bunyip-first.tgz).

Next run the authored [synthetic operator matrix](reader-inputs.json) with the same isolated runtime and separately grade its [expectations](reader-expectations.json). These are open combination and transfer diagnostics with same-operator preparation. Thoth's consumed period-ending Wampus results stand. The Wampus additions check a generic source adjunct on the compound obligation, the matched direct form, and missing-field and wrong-entity controls.

```
PYTHONPATH=. python evaluation/god-cryptid-closure/reader_matrix.py evaluation/god-cryptid-closure/reader-inputs.json <pinned-extracted-runtime> <new-output>
```

## Disposable lab freezes

Apollo–Ares freezes the third synchronized authority read as the decision point. The active, wrong-signature, wrong-binding, pre-check and post-check cases use the same verified native report and the actual receipt checker. A second process performs the explicit revocation barrier. The post-check case expects an already admitted write and records actual ordering.

Hestia's separate freeze covers healthy storage, an unavailable path, a damaged consumed marker and an already-observed Git effect with a malformed receipt. The latter must remain pending. There is no automatic recovery or inferred completion.

The instruction-record freeze uses the existing #132 development positive, rereads its native proof and projects the exact canonical assertion. Its separate cases exercise signing and binding, pre/post final-read revocation, competing Git write, restart, and post-effect interruption. Every attempt, independently observed ref and durable reservation is recorded separately.

From the checkout, obtain the B-Tests gate pinned by the existing controller guide. For each of apollo-ares, hestia and instruction-record, verify the corresponding hash file, run the exact public operator packet and score separately.

```
node evaluation/god-cryptid-closure/effect_lab.mjs <family-inputs.json> <pinned-gate.mjs> <new-output>
python evaluation/god-cryptid-closure/effect_score.py <new-output>/first.json <family-expectations.json> <new-score.json>
```

Pre-execution scorer readback corrected the admitted record field name from body_html to body. Inputs and expectations are unchanged. No matrix runs preceded the correction.

## First matrix outcomes and execution retry

Apollo–Ares 5/5, Hestia 4/4 and instruction-record 8/8 matched the frozen stages. First outputs, worker/revoker receipts, independent Git readback, durable outcomes and scorer output are in evidence. The post-effect restart stayed pending and performed no additional writer attempt.

The first synthetic reader attempt failed all 12 arms at the harness schema boundary with a missing budget field. There were zero native reader calls. Preserve the attempted operator bytes and first failures. The retry adds the exact already-declared budget copied from the original harness packet and checks canonical offsets plus original HTML byte offsets where emitted. Cases, sources, questions, expectations and reader bytes stay fixed. The score command also receives the operator input to independently check original byte coordinates.

```
python evaluation/god-cryptid-closure/reader_score.py <retry-output>/results.json evaluation/god-cryptid-closure/reader-expectations.json evaluation/god-cryptid-closure/reader-inputs.json <new-score.json>
```

## Reader retry outcome and matched Wampus follow-up freeze

The schema retry completed all 12 reader executions. Egyptian combinations scored four expected withholds and four misses. Only the opposite-polarity case reached named report proof. The first Wampus matrix matched the wrong-entity control. Its direct question returned a claim-free compound conflict with two records, and the adjunct forms stopped at interpretation. These first results do not isolate the adjunct effect.

The distinct Wampus X packet keeps the questions and exact fields while placing both supported fields in one record on the direct and adjunct arms. The third arm omits the location. The packet, its expectations and the unchanged reader and scorer are pinned in WAMPUS-FREEZE.sha256 before execution. The next reader_matrix.py command substitutes wampus-inputs.json and a new output directory; the scoring command substitutes wampus-expectations.json.

## Closure checkpoint

The single-source Wampus draw isolated a gap at interpretation. The direct arm returned two exact field claims. The adjunct complete and checked-partial targets both missed. The [closure register](RESULTS.md) links all first results, losses, blockers and next tests. The F05 private key matched its original seal. Durable off-workspace private recovery remains unverified pending an approved destination. Verify the final remote bytes and exact-head gates before merging evidence. The runtime stayed unchanged.

The Chronos project entries for GOD-CRYPTID-0017 retain the verified continuation, freezes, first results, schema failure and disposition as linked evidence checkpoints.

The first full clean verification at c744e4c9 had one Chronos test failure. C09 tried to promote the catalog's last row after adding project edges. The corrected test identifies the same FRUS candidate by typed endpoints and kind and still requires the original rejection. The uncorrected reproduction and corrected test output are retained. Chronos behavior and all reader and effect grades remain unchanged.
