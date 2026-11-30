# Editorial Footnote Mapping 01 — first result

2026-11-30. Al Note 0037 at
`da422d98820d825d6cccd8f44eb6b4d80a177568`. Freeze
`6e7800ceead0e95de1bbf4f6d72f0f834f8ed65e`. Tested candidate
`8ed569c2a2a7c1fab8a6a891e7b8e4d6d817b448`. Native production stays
at `824d28ce71aafeb69abed1d615cb6081c7aaf365`.

**12/12 frozen outcomes matched.** Zero incorrect accepted bindings
and zero execution failures. The full imported Document 21 body matched
from the pinned XML to the projector and the live eligible ledger record.
The first return, score, archive and preservation hashes are in the
[checkpoint receipt](evidence/checkpoint.json).

| Printed note and XML ID | Original note bytes in volume | Canonical note characters | Canonical pointer |
| --- | --- | --- | --- |
| 1 · `d21fn1` | [752399,752668) | [161,262) | None |
| 2 · `d21fn2` | [753171,753284) | [349,381) | Document 20 at [369,380) |
| 3 · `d21fn3` | [754254,754362) | [947,979) | Document 22 at [967,978) |

The [verified receipt](evidence/first.json) also records marker and
reference byte ranges, raw slice hashes, publisher revision, and the
ledger path, revision and profile. Expat gives marker locations and
nesting in the original byte slice. The mapper carries boundary markers
through a temporary copy of the unchanged projector's input, then
requires that stripping them reproduces the entire canonical body
byte-for-byte. It verifies a supplied receipt against a fresh reconstruction
and checks current source eligibility and corpus stability. All evidence
uses the untouched publisher volume and stable projected body.

| Control | Observed stop |
| --- | --- |
| Missing note | `unknown_locator` |
| Number and XML ID point to different notes | `locator_conflict` |
| Duplicate original number, under its own fixture pin | `duplicate_number` |
| Duplicate original XML ID, under its own fixture pin | `duplicate_xml_id` |
| Both XML identities swapped, visible text identical | `original_revision_mismatch` |
| Receipt identities swapped on unchanged XML | `receipt_mismatch` |
| Stale expected projection | `projection_revision_mismatch` |
| Changed XML markup with unchanged body | `original_revision_mismatch` |
| Ledger source withdrawn after receipt creation | `source_ineligible` |

Build took approximately 0.42 s in the first run. The twelve checks took
about 2.62 s total, including reconstruction and eligibility checks.
These are lab observations. The mapper holds only for bounded layouts
whose markers round-trip exactly. Unmapped layouts are rejected.

All twelve #154 editorial contracts and three earlier memorandum/absent
target contracts matched their retained normalized returns. Four existing
native documentary link tests passed. Reader, ranking, budgets and the
old projector were unchanged. [#158](../editorial-footnote-01/RESULTS.md)
retains 0/2 native answers. Native selection via the new receipt, a
fresh transfer run and independent assessment remain **NOT_RUN**.
