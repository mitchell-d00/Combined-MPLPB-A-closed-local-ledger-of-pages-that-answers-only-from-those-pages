# FRUS location and header stage diagnosis

Last reviewed: 2026-11-28.

The verified PR #136 release at `647b96fdbf6a0b0780403c8d909ca1d66ce189f3` ran unchanged from its published native wheel. The [freeze](FREEZE.json) pins the original corpus, projections, sealed consumed expectations and exact runtime. The observers and scorer were committed at `2c44aa61b6a897a1c294f382e1d1e1289aabc076` before execution. The [original FRUS baseline](../frus-correspondence-01/RESULTS.md) retains all 77 original grades and its separate held packet stays sealed.

| Cohort | Normal Strict Ask | Separate supplied-evidence verifier |
| --- | --- | --- |
| Original location misses | 0/15 complete. All 15 still miss at native proposal extraction | 15/15 exact literal-location obligations certified |
| Previously supported location/header controls | 5/5 complete with exact required citations | 5/5 exact literal-location obligations certified |
| False-premise or absent evidence controls | 3/3 withheld | 3/3 withheld after a separately supplied unrelated span |
| Relationship and withdrawal preservation | 5/5. DIRECT-01 and DIRECT-02 cite d157. Both withdrawals reach target verification and withhold. DIRECT-05 still withholds | Separate track, not supplied |

There were 28 normal executions on 26 distinct original questions, plus 23 diagnostic verifier executions. Neither phase had an execution failure. There were zero unsupported completions and zero lost protected outcomes. The source text was authentic public edition projection. The existing synthetic negative prompts were retained and are labelled separately in the original rubric.

## First stop for all 15 misses

Every missed literal question was recognized. Every expected span matched the canonical projection exactly, was in a currently eligible record, was covered by the original passage index and ranked retrieval within 12 passages and 8,000 characters, and reached the proposer. Every exact span crossed two units from the native sentence splitter. The existing literal proposer searches within one such unit and issued no candidate for any miss. There were no first stops at question recognition, ranking budget, native check of an admitted witness, or final citation. The detail is in [paired scores](paired-score.json) and the separate compressed traces. The supplied-evidence arm passed exact witness coordinates to the unchanged verifier only after the normal capture was sealed. It reread the complete eligible corpus to verify uniqueness and emitted no reader answer.

| Original cases | Printed boundary |
| --- | --- |
| LOC-01, -07, -13, -19, -25, -31, -37 | Numbered heading split after the document number and period |
| LOC-02, -08, -20, -32, -38 | Source note split between a citation fragment and a classification or other printed text |
| LOC-34, -40 | Telegram reference or subject marker following a numbered fragment |
| LOC-41 | Adjacent ordinary sentences |

## One proposed repair

For a recognized whole-question literal-location request, let the proposer locate the complete exact occurrence in an already ranked eligible canonical passage even when it crosses statement units. Preserve source ID, path, revision and exact contiguous span. Existing native proof must still reread the original with neighboring code points, enforce whole-word boundaries, verify one eligible owner across the complete bounded scan, and charge the existing passage and character budgets. The original question, scan caps, ranking and other proof paths stay fixed.

Prospectively freeze LOC-01 as the consumed positive, the existing missing words control LOC-43 and the delivery-premise control LOC-52 as withholds, plus a separately frozen clipped-word boundary and duplicate-owner contrast. Require the five exact citations and both relationship/withdrawal pairs to remain intact. This round stops at that proposal. The 15 normal misses remain misses. Independent semantic and historical assessment, native OOCC and human work remain NOT_RUN. Production dispatch stays inactive.
