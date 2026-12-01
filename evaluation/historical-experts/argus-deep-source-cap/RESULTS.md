# Argus Deep · Thirteen source admissions — first comparison

At thirteen admissions, both modes retained 61/61 baseline spans and recovered both late dates. Each returned 65 independently verified spans. Both modes passed four controls and preserved all seven original Strict Ask contracts. Unsupported completions and execution failures were both zero.

On AD-01 and AD-02, Eyes Open reached the late named source at positions 3 and 3. Adaptive reached it at 13 and 13. In both views the first exact date verification occurred within the crawl after source admission had finished. The date reached the user in the final report after the independent verification expert and closing state check. This demonstrates earlier inspection order on the fixed development cases. Both modes had the same final yield and verification stages.

| Mode | Retained baseline spans | Late dates | Exact spans | Controls | Strict Ask | HTML reads | HTML bytes | Investigation seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Adaptive | 61/61 | 2/2 | 65 | 4/4 | 7/7 | 42,330 | 30,169,394 | 10.730 |
| Eyes Open | 61/61 | 2/2 | 65 | 4/4 | 7/7 | 42,330 | 30,169,394 | 10.745 |

## When the late witness became available

Times are seconds from the start of native investigation. Extraction is provisional. Final availability is the return of the complete evidence report.

| Case | Mode | Named source admission position | Extraction entered | First exact date verification in crawl | Verification expert reread | Final report available |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| AD-01 | Adaptive | 13 | 0.052 | 0.065 | 3.108 | 4.821 |
| AD-02 | Adaptive | 13 | 0.056 | 0.070 | 3.516 | 5.350 |
| AD-01 | Eyes Open | 3 | 0.106 | 0.122 | 3.188 | 4.976 |
| AD-02 | Eyes Open | 3 | 0.054 | 0.070 | 3.398 | 5.129 |

## First-run costs by case

| Case | Mode | Returned sources | HTML reads | HTML bytes | Investigation seconds | Outcome |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| AD-01 | Adaptive | 13 | 20,527 | 14,661,015 | 4.821 | evidence_report |
| AD-02 | Adaptive | 13 | 20,527 | 14,619,961 | 5.350 | evidence_report |
| AD-03 | Adaptive | 1 | 290 | 200,680 | 0.143 | evidence_report |
| AD-04 | Adaptive | 1 | 435 | 296,525 | 0.151 | evidence_report |
| AD-05 | Adaptive | 0 | 33 | 22,495 | 0.046 | needs_recheck |
| AD-06 | Adaptive | 0 | 22 | 15,070 | 0.041 | needs_recheck |
| AD-07 | Adaptive | 2 | 496 | 353,648 | 0.179 | evidence_report |
| AD-01 | Eyes Open | 13 | 20,527 | 14,661,015 | 4.976 | evidence_report |
| AD-02 | Eyes Open | 13 | 20,527 | 14,619,961 | 5.129 | evidence_report |
| AD-03 | Eyes Open | 1 | 290 | 200,680 | 0.160 | evidence_report |
| AD-04 | Eyes Open | 1 | 435 | 296,525 | 0.156 | evidence_report |
| AD-05 | Eyes Open | 0 | 33 | 22,495 | 0.044 | needs_recheck |
| AD-06 | Eyes Open | 0 | 22 | 15,070 | 0.052 | needs_recheck |
| AD-07 | Eyes Open | 2 | 496 | 353,648 | 0.227 | evidence_report |

The investigation totals include repeated HTML reads in the census, eligibility and verification. The fixed character limit applies to admitted source bodies. The costs exclude the fixture mutations, ordinary Strict Ask, and scorer readback. The raw returns retain each separately metered phase. Elapsed time includes coordination and measures one execution per arm and case.

AD-03 left the suggestion unresolved. AD-04 left already ambiguous targets unexpanded. AD-05 activated the retired duplicate after lookup, raised the live target count from one to two, and discarded the old report. AD-06 withdrew the selected source after lookup, lowered its count from one to zero, and also discarded the old report. Both modes preserved one exact supported Strict answer and six zero-claim withholds from #182.

Both native implementations and the fixture snapshots are the same as #182. Only the shared source-admission cap changed. The historical 12-source retention miss remains at its own pin. Fresh transfer is NOT_RUN. The merge hold remains active. [Al Note 0053](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a8d1ff86ddd8a87805fd7a8fd9f2c41668f3dd1d/handoff/al-notes/0053-argus-deep-source-cap.md) · [12-source result](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a6438c4ef65d3f6bab75313a0634d557f902c752/evaluation/historical-experts/argus-deep/RESULTS.md) · [First scored returns](score.json).
