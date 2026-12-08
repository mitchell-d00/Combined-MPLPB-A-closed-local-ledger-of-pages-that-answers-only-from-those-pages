# Bounded conversation rewriting and factual routing

Last reviewed: 2026-12-08.

## Current shipping status

The bounded rewrite and factual-chat implementation from [#271](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/271)
merged into main through [#272](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/272).
The integrated source is present at corrected main commit
`a324775e92325b18e35d6f5230a435af5518a12d`. The merge's [Pages workflow](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/actions/runs/48092127749)
recorded a successful build and deployment.

This runtime extends finite question interpretation and the native single-selected-collection chat path. It does not add an open-ended model, general prose understanding or new pronoun-follow-up memory. Existing browse/greeting and explicit context behavior remain separate.

Strict Ask first runs the existing native reader. Supported/partial answers and source-proved conflicts retain their current contracts. When a complete declared phrase can bind an eligible body Name and field request, the new layer proposes a canonical native field question. Full names and unique suffix aliases, finite fillers, explicit typo entries and Sunday qualifiers are bounded interpretation rules. The layer never chooses a source value or asserts a conflict. Every eligible same-name appearance remains for the native verifier; retired, changed and profile-withheld records cannot supply an alias or conflict. A source-state recheck discards stale proposals.

Ambiguous entity/field binding, extra unrecognized conditions, exhausted inspection budgets and competing plausible role/admission labels withhold rewriting. A missing proof is not evidence that a fact is false or absent. One-record opening/closing pairs use the existing native compound-field checker; unresolved multi-record compounds withhold.

`mplpb-combined ask ROOT QUESTION --json` exposes the original question and, when applicable, `answer_contract.question_normalization`: canonical question, record bindings, rules, status and `normalization_is_evidence: false`. Native source claims retain exact quote/hash/offset citations. Explicit selectors, historical views, graph/hop requests and assisted modes retain their existing paths.

For a finite factual question in one selected local collection, native chat uses the same strict pipeline before unrelated reference skills. It reruns the complete native proof at final response validation. Zero-loaded Just chat does not silently gain a collection scope; multi-collection routing retains its existing separate paths. Refusals distinguish unbound wording, missing explicit fields and native source conflicts. Navigation is not relabeled as a supported fact.

## Sunday follow-ups in one selected chat

Ask “When does Riverside Museum open?” in one selected collection, then
“And on Sundays?” in the same chat. The reply shows the expanded question.
An explicit, eligible Sunday opening field must support the new answer. A
missing Sunday field yields a refusal, and competing values stay visible.
The same forms work for closing time. The previous answer never supplies the
Sunday value or its evidence.

The binding lasts for the next turn only. A greeting, topic switch, reset,
saved chat resume, collection or profile change, or a source-state change
requires another full question. The feature uses no model and provides no
durable memory or multi-collection inference. Strict Ask remains stateless.
See the [API contract](../JAVASCRIPT-API.md#bounded-sunday-follow-ups-in-selected-chat).

## Historical qualification

The original external wrapper and its 35/36 tuned and 20/23 supplied-held-out results remain in [Al review#269](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/269). The known withdrawn-page false ambiguity is retained. [The #271 development record](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/271) separates the unchanged native baseline, prospective policy, visible same-operator batch of 24 and subsequent candidate qualification. At tested runtime `19f124209b07b3676ebc718639b86014fbd8afc8`, the historical qualification passed 35/36 original, 23/23 supplied and 24/24 exposed replay cases. The 57 focused checks and 109 existing checks also passed. These batches are not blinded or independent. Original misses and separate corrections remain in the [full result](../handoff/betty/conversation-rewrite-01/RESULTS.md); final reporting-head CI is a separate PR receipt.

[Assignment](../handoff/al-notes/0085-bounded-conversation-rewrite.md) · [Current status](CURRENT_STATUS.md) · [Source limits](MPLPB.md#answers-and-their-limits)
