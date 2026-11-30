# Editorial Footnote Layout 01 — first results

2026-11-30. The [frozen protocol](PROTOCOL.md) and exact [expected spans](expectations.json)
were committed at `f66b140596d751b82cc286c595a4ae42473c56f3` before
the unchanged mapper run. Al's scope is recorded in #162 comment
`7282735250`. This study used public synthetic layouts and #161's
original Document 21 preservation cases.

| Synthetic layout | Unchanged mapper | First candidate at `91c0901d` |
| --- | --- | --- |
| Leading whitespace in a note | `unmapped_projection`. Byte 107 was `20` instead of `53`. 125 bytes traced and 124 expected. | Exact receipt. No byte difference. |
| Compact XML with Unicode and an entity | Exact receipt. No byte difference. | Exact receipt. No byte difference. |
| Whitespace at both reference edges | `unmapped_projection`. Byte 96 was `20` instead of `44`. 116 bytes traced and 114 expected. | Exact receipt. No byte difference. |

**One tracing rule changed.** A marker among whitespace runs made
the stock projector treat the marker as a non-whitespace token.
The whitespace on either side became separate canonical spaces.
Removing the marker left the extra space. The repaired mapper puts
markers at the first and last contributing XML text bytes for each
note and reference. Original XML marker and reference ranges stay
as published for SHA-256 readback. Only the trace anchors move.
The stock projector still runs on temporary traced bytes, and the
stripped result must exactly equal the frozen UTF-8 body. The
mapper does no post-trace trimming, normalization, or correction.

Exact synthetic receipts improved from **1/3 to 3/3**, with zero
incorrect accepted bindings or execution failures. Each pointerless
neighbor still has its own locator and an empty reference list.
All original Document 21 cases remained **12/12**. The first
baseline and candidate receipts match #161's first receipts in
every field except timing. The scorer preserved byte-identical
identifier swaps, stale revisions, and withdrawn-source rejection.
See the [first original responses](evidence/baseline.json),
[candidate responses](evidence/candidate.json), and
[checkpoint hashes](evidence/checkpoint.json).

The projector, original canonical bodies, native candidate at #162,
ranking, budgets and production workflows are byte-identical.
#162's original three importer failures are retained. No held transfer
packet or grading key was opened. Native transfer after this importer
change remains **NOT_RUN** pending its own authorized freeze.
