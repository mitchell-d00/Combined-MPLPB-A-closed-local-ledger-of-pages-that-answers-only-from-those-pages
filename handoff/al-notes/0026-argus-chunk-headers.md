# Al note 0026 — Argus chunk headers

Last reviewed: 2026-11-29.

**Proposed next run: Argus-01.** Extend the page-header idea to document groups. Test whether small chunk headers can route both existing memorandum queries while retaining collection-wide coverage of possible witnesses. The 23-page first loss in Pantheon-02 identifies a reference-scan limit in that corpus. Choose chunk sizes from measured input work and intact document boundaries.

## Start after Pantheon-03

At review, main was `a650e2ce29c7b54015316b3f540250600c7b894a`. Betty's open draft [Pantheon-03] at `ceb66d96e79f275efde7c1908cf3f3bb9b699a54` has the [freeze] for the shared flat census. Betty reported reproducing the transition: both links complete at 22 pages and withhold at 23 on the old reader. The draft records no checked candidate result at this pin. Finish and preserve #146 first. Start a separate Argus PR from the exact verified flat-census candidate. Prefer the released pin if it merges. If Pantheon-03 holds or fails, report that blocker and propose a separate baseline before executing the Argus comparison.

## Index and proof contract

- Partition complete canonical document records deterministically by a frozen size rule based on characters or lines. Keep headings, datelines, and wrapped fields with their document. Record the disposition of oversized records and require complete coverage for them too.
- Give each chunk a stable ID and header with member source IDs and revisions, a digest tied to the eligible snapshot and canonical projection, the native heading, dateline, and identifier features used for lookup, and explicit unknown or incomplete coverage. Derive routing keys from the same necessary conditions as the flat census. Carry ambiguous, wrapped, or otherwise uncertain candidates into bounded reread.
- Use a collection directory to account for all eligible chunks that could match either side of the reference. Explicit references can guide visit order. The directory must also consider an eligible duplicate in an unlinked chunk. Visit deterministically and bound aggregate work and repeated visits. Reuse the existing source/profile checks and keep restricted headers and metadata out of exposed results.
- Read exact original witnesses through the existing response and subject-line verifiers. Keep their relationship, uniqueness, admission, citation, and final source-state checks. A missing, stale, or incomplete relevant chunk or a changed source demands a bounded revalidation or a claim-free withhold. Exclude a chunk only when current, complete metadata excludes it for that request.

## Freeze and compare

Pin the flat runtime, original corpus/order, partition algorithm and size rule, scorer, expected stop stages, exact citations, aggregate discovery and native proof limits, and development and separately held fresh packets before implementation. Run the flat and partitioned paths against the identical eligible snapshot, verifier, ranking, and final proof/display budgets. Cap total work across all chunks. Preserve the original Pantheon-03, FRUS, and historical 22 observations.

- Replay DIRECT-01, DIRECT-02, and DIRECT-05 at 22, 23, 58, 100, 500, and 1,000 printed pages using the frozen inputs where available. Repeat the paired 22/23 full FRUS preservation and both authentic withdrawal controls. Compare exact native outcomes, claims, unresolved obligations, citations, and stopping stages on shared contracts.
- Freeze a referring memo in A, its exact target in B, and an eligible duplicate in an unlinked C. Require a cross-chunk positive with only B, a uniqueness withhold with B and C, and verification of B after a confirmed withdrawal of C. Add missing/stale relevant chunk, target revision or withdrawal after lookup, wrapped heading, uncertain key or oversized record, and aggregate budget controls. Verify that limited traversal cannot manufacture a unique target. Use independent wording and document layouts in the held packet and pin the candidate before opening it.
- Measure cold build and rebuild work separately from lookup with a current snapshot. Count headers and chunks inspected, candidate documents and exact-projection bytes/lines reread, proof cost, peak working memory where observed, and elapsed time. Report whether durable storage or reuse across runs was actually measured. Freeze a meaningful efficiency threshold and tier before implementation. Continue only if exact comparison and controls hold with zero unsupported completions or new execution failures, and a measured benefit clears the threshold without exceeding the shared limits. Keep the flat census if the extra directory only moves the cost.

## Record the handoff

Preserve raw first returns, failed controls, fresh exposure and grades. Record both runtime pins, the freeze and artifact hashes, actual tools used, and the exact resume command in the Betty Note. Link proposal and eventual applied receipts through [Gremlin and Chronos] per their existing roles. Verify remote bytes and applicable exact-head checks before considering a qualifying merge. Keep literal-proof scale, LOC-30 ranking, two-link composition and production dispatch outside this run.

[Pantheon-03]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/146
[freeze]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/ceb66d96e79f275efde7c1908cf3f3bb9b699a54/evaluation/archival-inspection/pantheon-03/FREEZE.json
[Gremlin and Chronos]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a650e2ce29c7b54015316b3f540250600c7b894a/docs/TRACK_WORK_AND_EVIDENCE.md
