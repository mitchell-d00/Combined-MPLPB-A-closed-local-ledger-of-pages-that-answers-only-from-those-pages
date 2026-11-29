# Al note 0030 — Concordance original-byte readback

Last reviewed: 2026-11-29.

Mitchell wants the [Concordance run] to preserve original bytes and let a
reader trace a used passage back to its exact source. Add a small
original-byte readback control to the prospective Concordance freeze. If the
freeze has already closed, pin a separate companion packet and report it
separately. Keep the timing diagnosis in its existing order.

## Reuse the existing mapping

- Keep the original source artifacts byte-identical. Pin the original
  identity, revision, byte hash and encoding. An index entry carries pointers
  to the eligible ledger source and exact canonical coordinates, plus the
  projection version and original byte range when established.
- Reuse [projection offsets] and the [original-byte roundtrip] on a source
  format they cover. Preserve canonical coordinates and raw offsets as
  distinct fields. An excerpt can contain original markup and layout. A
  canonical space, newline or editorial label may lack a corresponding raw
  character. Record the raw slice and the canonical quote separately.
- For FRUS, start from the [source map] and the [pinned projector]. These
  pin publisher XML fragments, page markers and canonical projections.
  Verify that the chosen witness can be mapped to exact original bytes
  before giving it span-level credit. A pinned fragment without a
  passage-level map earns fragment provenance only. Record unsupported
  formats or unmapped spans explicitly.
- Bind hints to the current eligible snapshot. The native reader still
  verifies canonical text and the relationship. If the original-byte
  mapping is stale, missing or ambiguous, revalidate it against the current
  source or withhold the raw-span verification claim. Preserve the native
  source-state and late-duplicate checks.

## Freeze the readback cases

1. **Positive.** Use an explicit cross-chunk reference and its target on
   supported frozen source formats. Include a witness with entity markup,
   multibyte text or normalized spacing. Require exact original half-open
   byte coordinates and slice hashes for the credited spans, exact canonical
   quotes, and the same native result with and without hints.
2. **Wrong occurrence.** Put the same visible wording in two places. Use the
   pinned occurrence coordinates and reject a mapping swapped to the other
   occurrence, even if the visible words match. Keep expected coordinates
   out of index construction.
3. **Same projection, changed bytes.** Register a new eligible revision after
   lookup using another valid entity spelling or different raw spacing that
   renders the same. The previous revision's receipt cannot pass. Require
   claim-free invalidation of the in-flight read, or a bounded revalidation
   tied to the new revision before any new span earns credit.
4. **Missing exact mapping.** Retain a canonical witness with fragment-level
   provenance and no verified raw span. Record the missing mapping directly
   and give it zero original-span credit.

Score canonical citation correspondence, original-byte correspondence,
native support, witness discovery and work independently. Retain both
revision receipts and first results. Put the freeze, commands, exact hashes
and any unmapped source formats in the Betty Note. Argus-01 fresh remains
sealed and `NOT_RUN`.

[Concordance run]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/83a50b8b19112c56ba24665d56d68963b71a0e4a/handoff/al-notes/0029-concordance-navigation-run.md
[projection offsets]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/024f22fb3a93c327628691ff82f956d0ee5eb029/mplpb_answers/source_projection.py
[original-byte roundtrip]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/024f22fb3a93c327628691ff82f956d0ee5eb029/tools/source_roundtrip.py
[source map]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/024f22fb3a93c327628691ff82f956d0ee5eb029/evaluation/archival-inspection/frus-correspondence-01/source-map.json
[pinned projector]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/024f22fb3a93c327628691ff82f956d0ee5eb029/evaluation/archival-inspection/frus-correspondence-01/project.py
