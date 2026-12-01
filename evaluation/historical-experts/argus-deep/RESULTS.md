# Argus Deep · Eyes Open first result

**Gate missed.** Eyes Open found the late requested date on both crowded questions. It retained 57/61 baseline exact native spans and displaced 4, so the frozen gate failed. Strict Ask matched on 7/7 cases. All four controls held in both arms. Unsupported completions and execution failures were both zero.

AD-01 and AD-02 each preserved the seed declaration and earlier requested date, and recovered the late requested date on `SRC-0013`. Adaptive order spent its twelfth admission on `SRC-0012`. Eyes Open visited `SRC-0013` third, then exhausted the same 12-source cap before `SRC-0012`. Each substitution added the target's identity and date and lost the cross-index lead's identity and date. Both arms returned 61 distinct verified spans across the packet. The loss is real under the frozen all-witness criterion.

AD-03 left the suggestion unresolved and AD-04 left both already eligible targets unexpanded. AD-05 made a retired duplicate eligible after lookup and observed the eligible count change from 1 to 2. AD-06 withdrew the selected source after lookup and observed 1 to 0. Both arms discarded all earlier observations and relation edges on those controls. Strict Ask retained one supported answer with the two expected Elm Reach Office citations and six zero-claim withholds.

## First-run case metrics

| Case | Arm | Returned sources | Requested witnesses | Verified native spans | Admitted body characters returned | Investigation HTML reads | Investigation HTML bytes | Investigation seconds | Stop |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| AD-01 | Adaptive | 12 | 2 | 25 | 1,125 | 18,759 | 13,398,255 | 4.539 | source_or_character_budget |
| AD-01 | Eyes Open | 12 | 3 | 25 | 1,089 | 18,759 | 13,398,255 | 4.362 | source_or_character_budget |
| AD-02 | Adaptive | 12 | 2 | 25 | 1,101 | 18,759 | 13,360,737 | 4.684 | source_or_character_budget |
| AD-02 | Eyes Open | 12 | 3 | 25 | 1,065 | 18,759 | 13,360,737 | 4.816 | source_or_character_budget |
| AD-03 | Adaptive | 1 | 0 | 3 | 86 | 290 | 200,680 | 0.145 | unresolved_target_identifier |
| AD-03 | Eyes Open | 1 | 0 | 3 | 86 | 290 | 200,680 | 0.156 | unresolved_target_identifier |
| AD-04 | Adaptive | 1 | 0 | 3 | 72 | 435 | 296,525 | 0.195 | ambiguous_target |
| AD-04 | Eyes Open | 1 | 0 | 3 | 72 | 435 | 296,525 | 0.178 | ambiguous_target |
| AD-05 | Adaptive | 0 | 0 | 0 | 0 | 33 | 22,495 | 0.042 | needs_recheck |
| AD-05 | Eyes Open | 0 | 0 | 0 | 0 | 33 | 22,495 | 0.043 | needs_recheck |
| AD-06 | Adaptive | 0 | 0 | 0 | 0 | 22 | 15,070 | 0.039 | needs_recheck |
| AD-06 | Eyes Open | 0 | 0 | 0 | 0 | 22 | 15,070 | 0.045 | needs_recheck |
| AD-07 | Adaptive | 2 | 0 | 5 | 168 | 496 | 353,648 | 0.178 | complete |
| AD-07 | Eyes Open | 2 | 0 | 5 | 168 | 496 | 353,648 | 0.196 | complete |

Full source order, projected work before invalidation, unresolved edges, active-mode status, snapshot disposition, and independent verified spans are in the retained raw returns and score. Returned source and character counts are zero on the two invalidation controls. Both controls had provisional target observations when state changed.

## Reads and timing by phase

The fixed native budget caps admitted bodies at 200,000 projected characters and 12 sources per question. The shared identity census, dependency rereads and verification are separate costs. Both arms made 38,794 HTML read calls totaling 27,647,410 UTF-8 bytes across the seven investigations. The score excludes the separate Strict Ask, fixture mutation and independent scorer readbacks from those totals. The corpus uses ASCII and LF, so each HTML read is counted at its exact byte length. Repeated reads count each time. Source visit counts and physical read counts measure different work.

| Phase | HTML reads, adaptive / Eyes Open | HTML bytes, adaptive / Eyes Open | Inclusive seconds, adaptive / Eyes Open |
| --- | ---: | ---: | ---: |
| Coordinator and dependencies | 37,914 / 37,914 | 27,024,870 / 27,024,870 | 0.000 / 0.000 |
| Eligible-source selection | 152 / 152 | 107,256 / 107,256 | 0.039 / 0.042 |
| Source-state snapshots | 256 / 256 | 180,868 / 180,868 | 0.083 / 0.085 |
| Native observation verification | 203 / 203 | 143,809 / 143,809 | 0.086 / 0.074 |
| Native event readback | 269 / 269 | 190,607 / 190,607 | 0.083 / 0.080 |
| Crawl | 0 / 0 | 0 / 0 | 0.079 / 0.082 |
| Scorer readback | 152 / 152 | 107,256 / 107,256 | 0.048 / 0.053 |
| Fixture mutation | 10 / 10 | 6,830 / 6,830 | 0.003 / 0.002 |
| Separate Strict Ask | 190 / 190 | 134,070 / 134,070 | 0.152 / 0.147 |

Phase times are inclusive and can overlap nested phases. Coordinator I/O is metered outside timed nested phases, while total investigation time includes coordinator work. Eyes Open examined 157 frontier entries in 0.173 ms of measured ordering work on returns that retained its ordering counters. Changed-state returns discard those counters. This is a single-run timing observation.

## Disposition

- Two named questions gain passed.
- All baseline spans retained failed.
- Control contracts passed.
- Strict parity passed.
- Exact verification passed.
- Expected strict outcomes passed.
- Limits held passed.
- Zero unsupported completions passed.
- Zero execution failures passed.

The focused historical suites passed 41 tests. The native CLI smoke verified explicit `--argus-deep` selection and an Eyes Open evidence report. An initial fixture-build command lacked the repository import path. It was corrected before the freeze and before either first arm ran. The pilot stopped at its first measured result. Fresh transfer and product UI remain NOT_RUN. The merge hold remains active. Eye sprint 07 measured reviewer navigation and retains its original result. [Al Note 0052](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a7e5bfe0ad17a0f0de02b445e03d488ed122454b/handoff/al-notes/0052-argus-deep.md) · [Eye sprint 07](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/4d2353a2d0bc85cd71836f07319f5e1c21e182d2/evaluation/eye-sprint/07-one-link/RESULTS.md) · [Exact score](score.json).
