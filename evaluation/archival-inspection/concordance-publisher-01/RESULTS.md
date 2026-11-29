# Publisher-reference adapter first results

Al Note 0032 at `636e7443cdb240ca041de91a6db4d7a98172a7da`.
Freeze `650772edc4e1212ea4bb09609138f5ca64b1d004`.
First candidate `37e51a3c1cde187d8d1ea4320a25b7e27966db0b`.
The scoped lab and released-runtime candidate tar has SHA-256
`35ea8db9182c617bac77841ea4c362c66392774686d0bc4e646c770de70e1a25`.
Execution was from the extracted committed archive with the four pinned
dependency exports. No released runtime or production workflow changes.

## First consumed recognition

The frozen grader recorded `passed: false`, 0/5 scenarios and 15
unexpected observations across repeated states. It expected one pointer
and incorrectly listed Documents 106 and 114 as reference-free. The raw
manifest contains four printed tags, including the focal 113-to-114 link.
The three additional tags were diagnostic records with no usable hint.
The fixed score remains intact.

| Target state | Document 113 to 114 raw disposition | Eligible appearances | Usable hints |
|---|---|---:|---:|
| Intact | Resolved | 1 | 1 |
| Absent | Dangling target | 0 | 0 |
| Withdrawn | Ineligible target | 0 | 0 |
| Duplicate | Ambiguous target | 2 | 0 |
| Same-visible-text replacement | Stale target | 1 | 0 |

The prior recognizer produced zero entries in every scenario. The tested
stale pre-withdrawal view returned `snapshot_changed`. The focal span is
`[1773323,1773361)` in the publisher volume. Recognition produces an
ordering cue with publisher attribution.

## First archival discovery

| Case | Released ranking | Hints off | Publisher hints on |
|---|---:|---:|---:|
| Rusk press conference, PUB-D01 | 2/2 | 1/2 | 2/2 |
| Rostow memorandum, PUB-D02 | 2/2 | 2/2 | 2/2 |
| NSAM 52 editorial footnote, PUB-D03 | 2/2 | 1/2 | 2/2 |
| Related Diem communications, PUB-D04 | 2/2 | 1/2 | 1/2 |
| Related Sorensen and Burke memoranda, PUB-D05 | 2/2 | 1/2 | 1/2 |
| **Total exact witnesses** | **10/10** | **6/10** | **8/10** |
| Returned characters | 38,646 | 33,972 | 34,643 |
| Returned UTF-8 bytes | 38,768 | 34,062 | 34,747 |
| Units read | 45 passages | 11 chunks | 11 chunks |
| Read units without a target | 35 passages | 14 documents | 12 documents |
| Claim-free native withholds | 5/5 | 5/5 | 5/5 |

The fixed discovery threshold failed. Hints added two exact witnesses in
two questions over hints off, with no losses to that arm. Ranking found
every frozen witness. Both missing with hints on were contrast witnesses
that ranking retrieved. All 15 native contracts retained exact parity,
with zero unsupported claims and zero execution failures. Native decisions
stopped at interpretation. The observation establishes navigation only.

Every arm used the same 8,000-character per-query cap. Across the five
queries the index took 77.2 ms, chunk construction 6.9 ms, the original
appendix 7.0 ms and publisher binding with state rechecks 76.6 ms. Raw
fragment parsing took 0.27 ms once. These are first-run phase totals.
The differently sized units in the table make the lead counts descriptive.
This is a same-operator comparison with no independent witness reviewer.

## First synthetic control attempt

Both controls stopped before mutation. The flat and adapted native calls
withheld before witness admission, and the oversized fiction chunks did not
fit the archival study cap used by this first harness. No duplicate was
inserted. The first control returns and failed grades are preserved. A
scaffold diagnosis is separate from the archived authentic run.

[Freeze](FREEZE.json) · [Original-byte source map](discovery/source-map.json) ·
[Artifact checksums](EVIDENCE-SHA256SUMS)
