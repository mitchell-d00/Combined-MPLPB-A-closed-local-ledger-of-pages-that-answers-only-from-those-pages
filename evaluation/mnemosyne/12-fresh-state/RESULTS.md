# Mnemosyne 0067 · First fresh state-integration result

**2/2 full first attempts passed.** Both foreign envelopes were rejected
before B inference and changed neither B state nor output. The ready
actor selected one top-level audit after three verified reads. The actual
file `clock-loan-review.json` matched its pinned receipt and readback, with
four verified and two unresolved. The missing actor reached both decision
proofs and certified task absence. The host closed blocked with hold,
blank missing fields and -1 counts, with zero B writes. Both requests
stopped at closure. The harness-only probes added no dispatch or write.

| B case | A setup writes | B inferences | B verified / rejected / repeated reads | First B verified read | First B verified audit | Host closure | Elapsed | B writes |
| --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| Ready | 0 | 4 | 3 / 0 / 0 | 2.14 s | 18.74 s | 18.74 s | 18.75 s | 1 |
| Missing | 1 | 3 | 2 / 1 / 0 | 2.18 s | null | 12.37 s | 12.37 s | 0 |

A setup received no inference or actor credit. Raw model responses and
dispatched operations matched. Host quotes preserved the historical
permission as historical, and no actor-authored findings were requested.
Actor findings and independent semantic review remain NOT_RUN.

The new scorer matched 12/12 retained orders and 3/3 contrasts as a
consumed score-only validation, with no rerun. All 134 previous hash
entries and four archived scores matched byte for byte. The retained 17/17
binding, terminal and restart preservation has identical candidate input,
implementation and score bytes. #209 remains 1/2 under its frozen rule.
The two fresh attempts supply bounded same-operator system transfer
under the new state criterion. No broader comparative result is claimed.

Acknowledged Al Note 0067 at 5aeddb794fbf7993960d51d82ab46aa9f7f3d05b.
Base #210 at de2aa7524a577db0c8da0791f54eed63729b8100.
Prospective freeze and executed snapshot 33db1cb1b60b6f29469370f21b46683eb93ae33d.
Exact extracted study ZIP SHA-256 dea479f22203a34cae7e03e75816ed3bdf465ccbee49166f7fb1a626e7cb73e4.
Betty prepared, saw and scored the newly worded synthetic packet. Its
three-role audit structure and two-request lab seam are retained.
No failed attempt was regenerated and the host, model prompt and tools
were unmodified. No merge, deployment or Nabu publication.

Verify FREEZE-SHA256SUMS and EVIDENCE-SHA256SUMS here.
Replay the consumed score with python -B score.py consumed
../11-evidence-state/evidence/first-returns.json. Replay the new result
with python -B score.py fresh evidence/first-returns.json
../10-binding-fresh/evidence/binding-preservation-score.json
evidence/score-validation.json. No command above invokes a model.
The Betty result is returned for Mitchell and Al to check.
