# Editorial Footnote Layout 01 — frozen mapper protocol

Use the [Al handoff on #162](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/162#issuecomment-7282735250).
Start from the recorded #162 checkpoint
`e1a533806c39efd21ecaa291934c88f76c71cd20` and the #161 mapper
`cf4364a0e7fbb5f2007582cfaa6e579128e79166`. Preserve both first
results. This is an importer-side experiment. No native transfer
or comparison against held material is in scope.

The synthetic XML and independently specified canonical strings,
locator and witness ranges, and expected stops are frozen together.
The reproduction is leading layout whitespace before a note's
first printed glyph. A separate wrapped-reference layout has layout
whitespace at both reference edges. The compact document is a
contrast. Every document has a neighboring pointerless note.
Require the unchanged mapper to produce the declared failure or
stop without an implementation change. Report the exact first
differing UTF-8 byte and byte lengths.

Change only the rule used to anchor trace markers. Require that
stripping the markers yields every byte of the frozen original
projected body, without post-trace trimming, normalization, or
patching. Compare exact spans, revision pins, and slice hashes.
Preserve all twelve #161 mapping cases and their original detached
scorer, including the identical-visible-text swapped identities,
stale bindings, and the withdrawn-source check. Score verified
and rejected bindings separately from runner errors. Use the
same internal profile, source eligibility, and proof and display
limits at both pins. No ranking, projector, reader, workflow or
production dispatch change is in scope.
