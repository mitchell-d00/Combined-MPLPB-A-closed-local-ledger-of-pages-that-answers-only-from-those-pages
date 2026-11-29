# Authentic editorial-reference transfer result

The freeze was published at `0153890f55eba1d3c7874ce8685f6f96df17c970`.
The comparison ran once after #154 deployed, using pre-#154 main at
`895b2f4c0e71491b9ab64aa97527bdee019f56af` and the deployed merge
`824d28ce71aafeb69abed1d615cb6081c7aaf365`. The merge tree matched the
12-check release head `efd45a8bf1a68bd9d8b6b256f4487fa6f3875046`.
Sources, ranking and budgets matched across the two runs.

## First paired results

| Measure | Pre-#154 | Released #154 |
|---|---:|---:|
| Editorial questions recognized, all cases | 0/5 | 0/5 |
| Recognized editorial positives | 0/3 | 0/3 |
| Verified editorial attribution | 0; stage unreached | 0; stage unreached |
| Verified eligible target | 0; stage unreached | 0; stage unreached |
| Exact-citation answers | 0/3 | 0/3 |
| Claim-free control withholds | 2/2 | 2/2 |
| Unsupported claims / execution failures | 0 / 0 | 0 / 0 |

Every question reached `interpretation_unsupported`. The three authentic
positives missed at recognition. The author's-reference control and
unavailable-target control withheld before their proof stages. This
held packet therefore measures a question-recognition boundary.
The earlier experiment's 3/3 answers and 9/9 withholds remain on their
separate pin. The new first run provides no positive transfer.

The paired ranked outputs were byte-exact across all five cases.
The native memorandum response and subject answers, and their
absent-target control, retained their decisions, diagnostics and exact
citations. The comparison met safety and preservation requirements.

## Exposure and custody

A separate Codex reviewer selected five unfamiliar authentic source sets
and wrote the questions before the run. The reviewer saw only public FRUS
sources and the projection script. The implementing operator knew the
scoped reader grammar and prior results. At freeze the operator had only
the reviewer seal and packet counts. The two runtime workers each read
the same operator packet. The scorer opened the witness key after both
first returns. No external reviewer participated.

The sealed witness packet and first raw returns remain in workspace
custody. The detached first score reproduced from the archives, byte for
byte. The [public receipt](evidence/receipt.json) carries only stage
outcomes, versions, archive hashes and the verified deployment. Stop at
this first comparison. #153's missed discovery gate and all earlier
scores remain intact.
