# Concordance-01 advisory navigation results

Last reviewed: 2026-11-29.

Freeze `45123026836b0c9ed6d0bae186982b118c744eae`. Archived advisory candidate `362cf03adf3c64c3d82c59800da977f2bce5b071`. Lab archive SHA-256 `a2c5dcb1ea0eb342a4727cb78e56a2829bd72c7be4edfaf9c527b1223840f25c`. Both arms used the released Pantheon-03 native wheel and the exact archived Argus adapter. The released flat reader stays active. [Separate lab PR](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/148)

## Original Argus timing diagnosis

The [phase profile](PROFILE.md) localized roughly four-fifths of the warm native route to the final source-state recheck. At 1,000 pages, Argus checked all 124 headers in 2.3–2.7 ms even when only one contained possible memoranda. The separately timed final check took 929–953 ms. The residual native parse, proof and output stage took about 248–254 ms. Initial passage indexing, cold directory build, and rebuild are reported separately. The reproduced aggregate timing and original Argus result remain distinct. The measurements do not establish a header-lookup optimization or a way to make the final source check cheaper.

## Frozen discovery comparison

| Packet | Arm | Exact eligible witnesses found | False leads | Chunk reads | Navigated UTF-8 bytes |
| --- | --- | ---: | ---: | ---: | ---: |
| Development | Hints off | 7/11 | 11 | 18 | 301,989 |
| Development | Hints on | 11/11 | 7 | 18 | 302,185 |
| First held | Hints off | 2/5 | 4 | 6 | 100,641 |
| First held | Hints on | 5/5 | 1 | 6 | 100,815 |

The six-case development packet met the frozen four-witness gain on exactly the same read count. The limits were three chunks and 63,000 canonical characters per question in both arms. Initial seed reads count against both budgets. The appendix is derived from printed identifiers, explicit record references, and exact printed index-term overlap. This tests navigation on sources with those features. The same operator authored and scored the synthetic cases. The held materials and raw held returns stay in the persistent permission-restricted workspace, with no external custody verification. The first held gate passed its separate two-witness requirement. Independent review stays NOT_RUN. [First held receipt](evidence/held-receipt.json)

| Development case | Hints off | Hints on | Native outcome in both arms |
| --- | ---: | ---: | --- |
| Explicit response across chunks | 1/2 | 2/2 | Exact support |
| Subject reference already in reading range | 2/2 | 2/2 | Exact support |
| Printed theme across three documents | 1/3 | 3/3 | Withhold relationship |
| Printed theme across two documents | 1/2 | 2/2 | Withhold relationship |
| Same-name false lead | 1/1 | 1/1 | Withhold identity |
| Explicit pointer to a withdrawn target | 1/1 | 1/1 | Withhold target |

False leads count navigated chunks without a frozen verified witness. The same-name distractor remained a possible lead. The native reader stayed claim-free on identity and theme cases. The retired target left the eligible appendix, and navigation rejected the prewithdrawal appendix against the new snapshot. Additional witnesses on the printed-theme cases earned discovery credit. They did not establish a native link, agreement, event, or identity.

## Native safety and parity

All 82 shared FRUS and withdrawal contracts matched on the released flat path, hints off and hints on. All 23 annotated Argus controls matched their frozen outcome with exact native and citation parity on shared cases. There were zero unsupported completions or new native execution failures. No hint became a support claim.

| Native route | Initial chunks | Inserted duplicate outcome | Fresh chunks | Fresh verified targets | Fresh outcome |
| --- | ---: | --- | ---: | ---: | --- |
| subject | 2 | `source_changed`, zero claims | 3 | 2 | Ambiguous at target verification, zero claims |
| response | 2 | `source_changed`, zero claims | 3 | 2 | Ambiguous at target verification, zero claims |

Actual printed identifiers yielded explicit hints on both calls. The test added a newly eligible, unlinked third chunk after hint lookup and before final source validation. The follow-up rebuilt against current membership, found both exact eligible targets, and withheld. Known missing and stale coverage had their own controls.

## Timing of the advisory path

A separate timing replay on the two consumed explicit cases used one warmup and twelve calls per arm with alternating order. The warm setup holds the appendix and directory fixed. It times advisory navigation and the original native proof separately. Initial indexing and construction are outside the warm proof calls. Medians in milliseconds are timed independently.

| Case | Directory build | Appendix build | Navigation off / on | Native parse, proof and output off / on | Final recheck off / on | Whole warm call off / on |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| C-D-REF-1 | 2.509 | 1.098 | 0.054 / 0.063 | 2.646 / 2.645 | 5.245 / 5.178 | 8.048 / 8.068 |
| C-D-REF-2 | 1.758 | 1.143 | 0.055 / 0.064 | 2.539 / 2.501 | 5.336 / 5.122 | 7.957 / 7.827 |

On the separate withdrawal case, appendix construction took 1.327 ms and construction on the new eligible snapshot took 0.854 ms. The rebuild excluded the withdrawn record. The warm navigation itself took slightly longer with hints in both timed cases. The small mixed whole-call differences do not demonstrate a speed gain. Read counts stayed equal, and the development hints arm read 196 more bytes. The observed gain is exact witness discovery within the frozen traversal budget. No durable or cross-process reuse was measured.

This lab result leaves production unchanged. PR #147 stays recoverable and unmerged. Its own held fresh remains sealed and NOT_RUN. Literal proof scale, LOC-30 and held historical Sprint 4 stay separate.

[Betty Note and commands](BETTY_NOTE.md) · [Evidence checksums](EVIDENCE-SHA256SUMS)
