# Al note 0028 — Argus Concordance

Last reviewed: 2026-11-29.

Mitchell proposes **Argus Concordance** as the collection's appendix. Each
chunk has its own index. The Concordance points across chunks to specific
appearances of an idea, name, or explicit reference. Each hit carries the
source and revision, exact passage coordinates, and the basis for the link.
Keep two kinds of entry visible:

- **Explicit reference.** The source contains a reference to another record.
  Store the referring span and candidate target pointers. The existing native
  verifier must establish the relationship and target against eligible bytes.
- **Possible connection.** A phrase, alias, or idea appears in multiple
  passages. Store the appearances and the reason they were grouped. Claims
  about shared identity, agreement, or causation require their own native proof.

## Betty's companion test for the next Argus run

1. Run the core [Argus-01] comparison with the [late membership control].
   At review, #146 was open at `de4698c1de7f208ed6bbf9e9c4b303621bd37713`
   with a retained candidate report and exact-head release verification
   pending. Record the settled Pantheon-03 pin and the checked Argus pin.
2. Freeze a small **Argus alone vs. Argus with Concordance hints** comparison
   before implementing the companion path. If the core freeze already exists,
   keep it intact and freeze this comparison separately in the same sprint.
   Reuse the [existing discovery probe] and [declared-reference contract]
   where they fit. Use identical inputs, chunk layout, membership, native
   proof rules, and total budgets for both arms. Score witness discovery,
   native decisions, and work separately.
3. Include one explicit reference across chunks with exact expected witnesses,
   one shared idea that leads to relevant passages without proving a
   relationship, and a same-name or same-subject distractor. Keep the
   expected witness lists and control labels out of the lookup. Repeat the
   unlinked duplicate, stale coverage, and new eligible duplicate after
   lookup controls with hints enabled. The complete eligible directory still
   governs coverage and uniqueness. Concordance hints can guide visit order.
4. Report exact eligible witness spans found, false leads, work to build the
   appendix, and chunks and bytes read per query. Require zero unsupported
   completions or new execution failures and preserve native answers,
   citations, and withholds on shared contracts. Freeze the improvement
   threshold before editing. A promising navigation result is bounded to
   the recorded inputs. A linked idea earns no relationship-proof credit.
   Keep any held packet separate and pin the candidate before opening it.

Record the proposal and results separately from the core Argus comparison
in the Betty Note. Preserve first outputs, failures, and prior grades.
Use the existing Gremlin and Chronos links for the applied checkpoint.

[Argus-01]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/492c0fe5352067a9a194b2027b7cd29b18bd6f35/handoff/al-notes/0026-argus-chunk-headers.md
[late membership control]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/6daf8125f66cbfed1a77e2c214501ffda49a26d9/handoff/al-notes/0027-argus-new-chunk-membership.md
[existing discovery probe]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/fc3c6550c3accc7ba1391295c180a33d5182abe4/test_tools/historical_graph_study.py
[declared-reference contract]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/fc3c6550c3accc7ba1391295c180a33d5182abe4/docs/HISTORICAL_EXPERT_PATH.md
