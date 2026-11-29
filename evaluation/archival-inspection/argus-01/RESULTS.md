# Argus-01 chunk-directory comparison

Last reviewed: 2026-11-29.

**Keep the released flat census.** Functional comparison **PASS**. Measured efficiency **HELD**. The deployed flat baseline is `024f22fb3a93c327628691ff82f956d0ee5eb029`. The frozen Argus adapter is `0567ca52ab573a55286bddd2609e63b9eba0cf24`. Freeze `ac5d4def0441ab084a1a55acf787067e996ea4af` and candidate archive SHA-256 `ef84273585ab66fa32186455ea61a86b7509206f48298bc3bc3cbc5304ba2fd0`. [Separate lab PR](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/147)

## Exact functional comparison

| Pages | Exact links | Full native matches | Headers checked | Candidate chunks | Eligible records |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 22 | 2/2 | 77/77 | 2 | 1 | 12 |
| 23 | 2/2 | 77/77 | 3 | 1 | 13 |
| 58 | 2/2 | 3/3 | 7 | 1 | 48 |
| 100 | 2/2 | 3/3 | 12 | 1 | 90 |
| 500 | 2/2 | 3/3 | 63 | 1 | 490 |
| 1,000 | 2/2 | 3/3 | 124 | 1 | 990 |

At 22 and 23 pages the two arms replayed all 77 questions. At larger tiers they replayed both links and DIRECT-05. The full comparison includes outcome, text, claims, missing obligations, citation coordinates and native diagnostic stage. The largest tier reread 4 possible memoranda, 19,435 canonical characters and 105 lines. Worker peaks at that tier were 96.8 MiB flat and 97.2 MiB chunked.

## Coverage, ambiguity and mutation

The development arms matched 17/17 flat and 23/23 chunk expectations. Their 17 shared primary contracts were compared directly. Both authentic withdrawal controls matched 2/2. The separate lab coverage contrasts check stale and missing headers and the aggregate visit budget. The native controls use the released eligibility, exact citation and final source-state guards.

| Route | In-flight eligible chunks | In-flight stop | Next-read eligible chunks | Verified target count | Next stop | Claims on both calls |
| --- | ---: | --- | ---: | ---: | --- | --- |
| response | 2 | `source_changed` | 3 | 2 | `target_verification` | 0 and 0 |
| subject | 2 | `source_changed` | 3 | 2 | `target_verification` | 0 and 0 |

Each insertion happened after exact witnesses were offered and before final verification. The added duplicate carried a distinct eligible source identity in a new unlinked chunk. The old snapshot withheld in flight. The next read included the new membership and withheld on the two eligible exact targets. The existing duplicate also withheld until a confirmed withdrawal left one eligible target.

## Measured work and decision

The 1,000-page timing comparison reused the same eligible snapshot and exact native verifiers. The flat-reuse control caches a process-local flat census. Both arms have one excluded warmup, then twelve interleaved lookups per route. Rebuild follows the same withdrawal of an irrelevant record, with the new eligible snapshot. Warm time includes candidate proof and final source-state checking. Initial passage-index construction is outside this timer. No durable cache was measured.

| Route | Cold build flat / chunk (ms) | Rebuild flat / chunk (ms) | Warm median flat / chunk (ms) | Warm savings | Build + 12 savings |
| --- | ---: | ---: | ---: | ---: | ---: |
| DIRECT-01 | 249.5 / 301.1 | 240.9 / 246.3 | 1143.7 / 1164.7 | -1.84% | -2.52% |
| DIRECT-02 | 253.6 / 267.8 | 232.3 / 245.1 | 1138.9 / 1137.5 | 0.12% | 0.88% |

The prospective gate requires at least 15% warm lookup plus proof savings and 10% amortized savings on both routes. The lab prototype does not qualify for promotion. The released flat routine stays in use.

The production reader and release workflow bytes stayed unchanged during Argus. The public archive retains first returns and the checked comparisons. Held fresh remains sealed unless the preceding gates qualify. Independent historical and semantic scoring, held Sprint 4, literal proof scale, LOC-30 ranking and two-link composition retain their recorded scopes.

[Betty Note and commands](BETTY_NOTE.md) · [Evidence checksums](EVIDENCE-SHA256SUMS)
