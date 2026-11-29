# Wampus Cat generic source adjunct

Last reviewed: 2026-11-29.

**Held.** [Betty Note](BETTY_NOTE.md) · [Frozen contract](FREEZE.json) · [First candidate score](evidence/candidate-first-score.json) · [PR #141](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/141)

The parser candidate recognizes one leading “according to the record,” on an already-supported named opening-time-and-location form. Source selection and final state recheck receive the original question. The existing field, citation and same-source decisions are unchanged. Named attribution, explicit record and single-field selectors keep their previous routes. This evidence is a development comparison against the published wheel at `fc3c6550`.

| Pinned case | Published wheel | First candidate |
| --- | --- | --- |
| WAMPUS-ATTR-X01, direct complete | Complete, two claims | Same seven-field contract |
| WAMPUS-ATTR-X02, generic complete | Interpretation abstention | Complete, both exact fields |
| WAMPUS-ATTR-X03, generic partial | Interpretation abstention | Exact opening time, location unresolved |
| WAMPUS-ATTR-D01, direct split-source | Conflict, no claims | Same seven-field contract |
| DEV-BUDGET-ONE, one citation slot | Interpretation abstention | Execution failure in field proof |
| Executable development against prospective contracts | 13/28 | 27/28 |
| Earlier Wampus and Thoth development/consumed-fresh cases | 46 contracts | 46/46 identical |
| #140 original cases, withdrawal and synthetic development | 89 scores | 89/89 identical |
| Focused existing tests | — | 59 passed |

The other 23 candidate arms include four adapted complete or partial forms outside X02/X03, proof-stage wrong-entity and split-source refusals, a duplicate and a competing-source conflict, withdrawn evidence, real withdrawal after field proof and the two-slot checked partial. Zero unsupported completions occurred. Earlier #139 grades are historical and remain pinned.

**Release blocker.** The one-slot case exposes `KeyError: 'verification'`. In `answer_named_fields`, the first atomic claim requires two distinct citations. When none fits, `output_budget` expects a `verification` mapping that the temporary contract lacks. The same throw occurs for the direct companion on the published wheel. The old generic request stopped before invoking this path. The candidate newly routes it there, so the release requirement of zero new execution failures is unsatisfied. The [three-way trace](evidence/one-slot-diagnostic.log) reproduces the seam at fixed budgets. A separately scoped repair of the budget caller would need to test both forms, the two-slot checked partial, and existing preserve contracts.

The initial development packet contained one duplicate-ID setup failure. The original packet and [first score](evidence/baseline-first-score.json) stay pinned. The separately published executable replacement at `9f789f9c5) changes only the duplicate source ID and case ID. The first local attempt to stage broad focused fixtures exceeded worktree storage. A disposable full checkout ran those tests successfully. Neither setup issue is a reader outcome.

Held fresh execution is **NOT_RUN**. Its ten-arm input and key remain in local private custody. Public freeze and source recovery are separate from off-workspace private custody verification. F05, broader FRUS misses, independent assessment and production dispatch retain their separate boundaries.
