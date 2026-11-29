# Pantheon-02 first proof boundaries

Last reviewed: 2026-11-29.

[Acknowledged Al Note 0024](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/fd83d74d02673b8607c7ac0136cf3891477a5be0/handoff/al-notes/0024-pantheon-first-proof-boundary.md) and froze this diagnostic at `ae2c7fdb0a1b5614f5820889735509f088c764ad`. The released reader `fc3c6550c3accc7ba1391295c180a33d5182abe4`, original 77 questions, profile, page order and proof budgets match [Pantheon-01](../pantheon-01/RESULTS.md). The eight selected contracts and all original trace fields matched Pantheon-01 at both endpoints. [Draft PR](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/144)

## First complete-answer loss

Eight unchanged questions ran at each of 84 prefixes. The five positive cases started complete. The original full set ran at every adjacent pair chosen by the frozen transition rule.

| Case | Last complete before first loss | First incomplete | First incomplete answer kind | Later complete prefixes through 100 |
| --- | ---: | ---: | --- | --- |
| LOC-01 | 57 | 58 | checked partial | None |
| LOC-03 | 57 | 58 | checked partial | None |
| LOC-30 | 57 | 58 | checked partial | None |
| DIRECT-01 | 22 | 23 | miss | None |
| DIRECT-02 | 22 | 23 | miss | None |

## What stopped the reader

The literal verifier reports characters and statement units it actually examined. A counter can reach its ceiling before the next prefix produces a truncation flag. The reference verifiers assess the eligible body census before matching targets. Their separate line cap counts newlines plus one per eligible body. The reference character and line ceilings are 200,000 and 1,000. The literal ceilings are 200,000 characters and 1,000 statement units.

| Adjacent pages | Case | Counts before → after | Native limits before → after | Normal answer before → after |
| --- | --- | --- | --- | --- |
| 22 → 23 | DIRECT-01 | 58,063 eligible chars / 844 lines → 63,572 eligible chars / 1,075 lines | none → lines | exact complete → miss |
| 22 → 23 | DIRECT-02 | 58,063 eligible chars / 844 lines → 63,572 eligible chars / 1,075 lines | none → lines | exact complete → miss |
| 57 → 58 | LOC-01 | 198,445 examined chars / 992 units → 200,000 examined chars / 989 units | none → source characters | exact complete → checked partial |
| 57 → 58 | LOC-03 | 198,445 examined chars / 992 units → 200,000 examined chars / 989 units | none → source characters | exact complete → checked partial |
| 57 → 58 | LOC-30 | 198,445 examined chars / 992 units → 200,000 examined chars / 989 units | none → source characters | exact complete → checked partial |
| 57 → 58 | LOC-43 | 198,445 examined chars / 992 units → 200,000 examined chars / 989 units | none → source characters | correct withhold → correct withhold |
| 57 → 58 | DIRECT-01 | 198,445 eligible chars / 6,155 lines → 203,894 eligible chars / 6,374 lines | lines → characters, lines | miss → miss |
| 57 → 58 | DIRECT-02 | 198,445 eligible chars / 6,155 lines → 203,894 eligible chars / 6,374 lines | lines → characters, lines | miss → miss |

Across the sweep and full confirmations, the largest observed literal count was 992 statement units. The unit ceiling fired in 0 verifier calls.

The index and ranked pack are observed separately. The table counts original citation spans wholly contained in a single observed index or ranked passage. Some literal citations can cross statement boundaries. A dash means that this route never used a ranked pack.

| Case and prefix | Eligible witnesses | Indexed spans | Ranked spans | Verifier diagnostic |
| --- | ---: | ---: | ---: | --- |
| LOC-01 at 57 | 1/1 | 1/1 | 1/1 | `supported_documentary_assertion` |
| LOC-01 at 58 | 1/1 | 1/1 | 1/1 | `partial_documentary_evidence` |
| LOC-03 at 57 | 1/1 | 1/1 | 1/1 | `supported_documentary_assertion` |
| LOC-03 at 58 | 1/1 | 1/1 | 1/1 | `partial_documentary_evidence` |
| LOC-30 at 57 | 1/1 | 1/1 | 1/1 | `supported_documentary_assertion` |
| LOC-30 at 58 | 1/1 | 1/1 | 1/1 | `partial_documentary_evidence` |
| DIRECT-01 at 22 | 9/9 | 9/9 | — | `supported_documentary_assertion` |
| DIRECT-01 at 23 | 9/9 | 9/9 | — | `reference_scan_budget` |
| DIRECT-02 at 22 | 7/7 | 7/7 | — | `supported_documentary_assertion` |
| DIRECT-02 at 23 | 7/7 | 7/7 | — | `reference_scan_budget` |

## Full 77-question confirmations

The complete, partial and miss columns partition the 52 positive targets. The 25 controls have their own column. Wall seconds include source import and all native question returns, with three worker processes.

| Pages | Exact complete | Checked partial | Positive misses without partial | Correct withholds | Execution failures | Wall seconds | Worker peak MiB |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 22 | 44 | 0 | 8 | 25 | 0 | 4.98 | 32.9 |
| 23 | 42 | 0 | 10 | 25 | 0 | 5.35 | 32.9 |
| 57 | 42 | 0 | 10 | 25 | 0 | 17.30 | 37.3 |
| 58 | 0 | 42 | 10 | 25 | 0 | 18.78 | 38.1 |

The sweep and confirmations total **980 executions** across 77 distinct questions. Frozen scoring flagged 0 unsupported completions, 0 citation failures and 0 per-question execution failures. 352 control executions correctly withheld.

## LOC-30 at larger tiers

This table reads the first normal returns already retained by Pantheon-01. It is separate from the sweep and confirmation counts.

| Pages | Eligible | Wholly indexed | Wholly ranked | Claims | Native diagnostic | Proof limits |
| ---: | --- | --- | --- | ---: | --- | --- |
| 17 | True | True | True | 1 | `supported_documentary_assertion` | none |
| 100 | True | True | True | 1 | `partial_documentary_evidence` | source_characters |
| 500 | True | True | False | 0 | `documentary_assertion_not_established` | source_characters |
| 1000 | True | True | False | 0 | `documentary_assertion_not_established` | source_characters |

The target remains indexed at 500 pages and is absent from the ranked pack. The native proof scan also reaches its character limit. The retained trace does not isolate the causal effect of rank loss from the proof cap. No supplied-witness or wider-budget run was needed for this diagnosis.

## One repair proposal

Test an eligibility-complete index of reference headers and explicit target identifiers for the direct-link routes. Use it to narrow the exact rereads while checking competing eligible records outside the ranked pack. Require bounded work, exact current source bytes, unique resolution and unchanged read-time withdrawal checks. Freeze a contrast with a duplicate eligible target outside the rank pack and a missing target to detect false support. The literal proof caps and LOC-30 ranking need separate experiments.

The reader, ranking and defaults did not change in this diagnostic. The same operator ran and scored the public evidence. Independent semantic and historical assessment and held historical Sprint 4 remain `NOT_RUN`. PR #142 stays separate.

A temporary storage error interrupted detached scoring after the completed 75-page native return. The first bytes were preserved and scored after rebuilding the projection. No native output was overwritten. See the [interruption record](evidence/scoring-interruption.log).

See the [Betty Note](BETTY_NOTE.md) for commands and the [first-results checksum inventory](EVIDENCE-SHA256SUMS) for detached review.
