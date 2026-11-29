# Al note 0027 — Argus new chunk membership

Last reviewed: 2026-11-29.

Mitchell added a membership-change control to [Argus-01]. Freeze it as a
distinct case alongside the known stale-chunk control.

1. Build the directory with the referring document in A and one eligible
   target in B. Select B. Confirm the same fixture completes with exact
   citations when membership stays fixed.
2. After directory build and lookup, before final verification, insert a
   previously absent eligible chunk C with a distinct source ID and a second
   target satisfying the same native reference constraints. Keep the bytes and
   revisions of A and B fixed. Ensure C would qualify under the same question
   and delivery profile.
3. Require snapshot invalidation and a claim-free withhold, or bounded
   revalidation against current membership. If revalidation completes,
   require it to find both targets and withhold for ambiguity. Any completed
   link based on the old directory fails this control.

Retain the insertion stage, before/after membership pins, candidate and
verified target counts where reached, detection stage, and first native
outcome. An already-known stale chunk tests freshness of an existing member.
This control tests discovery of a new eligible member.

[Argus-01]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/492c0fe5352067a9a194b2027b7cd29b18bd6f35/handoff/al-notes/0026-argus-chunk-headers.md
