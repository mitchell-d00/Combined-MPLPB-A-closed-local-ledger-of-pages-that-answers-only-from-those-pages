# Al Note 0059 · Recovery cost

Last reviewed: 2026-12-02.

Spin 2 is closed on the first measured result. The separately frozen public archive contains **471 records and 3,111,233 bytes** from `a13da6d14cfa996d16e8625f649b335af4211f5a`. The readable revision range is that one exact Git revision. Historical decisions inside it cite their original revisions. The [inventory](archive.json) pins every byte by recorded Git blob and length and lists the usable entry points. The reviewer README uses pinned SHA-256 `2e1d74d594a91dda4911dc2ff92a9210381ab77ce9b403638ac33a9ac6357748`. The packet has no live Nabu entry.

The separate freeze `bdee30d3a7161c44535727128dbeed6ccb1153ec` pins two recovery cases, their required decision fields, evaluator-key digest, comparator, limits and the identical tools reused from Spin 1. A working locator opened the real pinned record. The controlled miss returned an index miss while leaving the ordinary search and all record permissions intact. The harmless preflight verified identical record bytes after recovery and retained the first failure and a repeated read. Four fresh AI reviewer sessions each saw a working and a miss condition. Matched pairs reversed the case order. Human and independently administered review are NOT_RUN.

## First results

| Measure | Working locator | Controlled miss |
| --- | ---: | ---: |
| Exact original record and revision | 4/4 | 4/4 |
| Complete decision context, frozen rubric | 3/4 | 2/4 |
| Total lookup attempts | 16 | 22 |
| Successful pinned record opens | 12 | 12 |
| Searches | 4 | 6 |
| Failed lookups | 0 | 4 |
| Repeated reads, included in totals | 4 | 4 |
| Budget stops | 0 | 0 |
| Payload bytes delivered | 84,216 | 88,741 |
| Summed reviewer elapsed seconds | 132.46 | 155.34 |
| Summed gateway dispatch seconds | 0.194 | 0.260 |

Time begins with the primary attempt and ends at the sealed return. The elapsed totals include incomplete attempts and overlap across concurrent reviewers. Search and read choices are the measured reviewer operations. The gateway logs include failed responses and repeated reads in payload byte counts. Tool framing, underlying storage I/O and active preparation time were unmeasured. One reviewer reported a malformed wrapper call that failed before the gateway. It adds one known attempt across the run, with its case and arm unassigned and byte and time costs unmeasured. [Coordination-cost receipt](coordination-cost.json).

### Matched overhead at equal completeness

Two of the four pairs met the full-context criterion in both views. Both were Bunyip case R01. Each recovered the interrupted decision, original checkpoint, unavailable private-case counts, and the later clean release's bounded reuse without closing the original missing checks.

| Pair | Extra attempts | Extra bytes | Extra elapsed seconds |
| --- | ---: | ---: | ---: |
| R01, s1/s2 | 2 | 2,416 | 6.60 |
| R01, s3/s4 | 2 | 2,529 | 2.11 |
| Mean for these two complete pairs | 2 | 2,472.5 | 4.35 |

The extra attempts were one failed primary lookup and one fallback search. Successful record opens and repeated reads were equal in both pairs. Mean extra gateway dispatch time was 0.040 seconds. These matched figures describe this packet and model-session setup.

R02 recovered the exact Eshu hold record and all frozen citations in all four attempts. The frozen field matcher accepted one complete answer. Its ambiguity pattern omitted variants such as “two eligible owners,” and its claim-count pattern rejected wording such as “one surviving textual-occurrence claim.” The first responses retain the composition rationale and the original grades remain as scored. Neither R02 pair enters the equal-completeness overhead calculation. Its attempts, bytes and time remain in the arm totals.

## Resume and verify

From a checkout of this draft, a finished reviewer shows no pending cases. Verify the archived first scores with the separate evaluator key named by the frozen digest. Never reopen an already sealed first return.

```bash
d=evaluation/archival-inspection/al59-recovery
g=evaluation/archival-inspection/al59-discovery
(cd "$d" && sha256sum -c FREEZE-SHA256SUMS && sha256sum -c FIRST-SHA256SUMS)
python -B "$g/gateway.py" . "$d" s1 start
python -B "$g/score.py" . "$d" /path/to/approved/spin2-key.json
```

[First returns and attempt logs](logs/) · [Field scores](first-score.json) · [Paired deltas and complete-case filter](paired-costs.json). This result does not pool with the original 22-check local audit or Spin 1. The archive method measures navigation and recovery over pinned records. README and Nabu publication follow Outside's separate work.
