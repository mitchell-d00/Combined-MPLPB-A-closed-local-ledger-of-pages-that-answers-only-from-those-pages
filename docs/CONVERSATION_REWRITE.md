# Bounded conversation rewriting and factual routing

Last reviewed: 2026-12-12.

## Current shipping status

**Current use, reviewed Saturday, December 12, 2026:** Ask complete questions
about listed hours, directors, architects/designers and adult/child ticket prices;
use the supported next-turn Sunday question after a single opening/closing answer.
Record-field questions also accept the documented whole-question forms and
source-field aliases. The [current capability guide](READER_CAPABILITIES.md)
provides working examples, the fresh replay and precise remaining limits.
Read the dated shipping checkpoints below as the repair chain into this behavior.

The bounded rewrite and factual-chat implementation from [#271](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/271)
merged into main through [#272](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/272).
The integrated source is present at corrected main commit
`a324775e92325b18e35d6f5230a435af5518a12d`. The merge's [Pages workflow](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/actions/runs/48092127749)
recorded a successful build and deployment.

The rewrite and factual-chat work above is a retained shipping checkpoint.
[#274](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/274)
subsequently shipped bounded Sunday follow-ups at
`9047b1faddfa7ba7eebebaf211505319faf51afb`; its [Pages deployment and live checks](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/actions/runs/48143786179)
passed. This runtime extends finite interpretation and single-collection
chat. It adds no open-ended model, general prose understanding or durable
memory. The limited one-turn follow-up is described below; existing
browse/greeting and explicit context behavior remain separate.

Strict Ask first runs the existing native reader. Supported/partial answers and source-proved conflicts retain their current contracts. When a complete declared phrase can bind an eligible body Name and field request, the new layer proposes a canonical native field question. Full names and unique suffix aliases, finite fillers, explicit typo entries and Sunday qualifiers are bounded interpretation rules. The layer never chooses a source value or asserts a conflict. Every eligible same-name appearance remains for the native verifier; retired, changed and profile-withheld records cannot supply an alias or conflict. A source-state recheck discards stale proposals.

Ambiguous entity/field binding, extra unrecognized conditions, exhausted inspection budgets and competing plausible role/admission labels withhold rewriting. A missing proof is not evidence that a fact is false or absent. One-record opening/closing pairs use the existing native compound-field checker; unresolved multi-record compounds withhold.

`mplpb-combined ask ROOT QUESTION --json` exposes the original question and, when applicable, `answer_contract.question_normalization`: canonical question, record bindings, rules, status and `normalization_is_evidence: false`. Native source claims retain exact quote/hash/offset citations. Explicit selectors, historical views, graph/hop requests and assisted modes retain their existing paths.

For a finite factual question in one selected local collection, native chat uses the same strict pipeline before unrelated reference skills. It reruns the complete native proof at final response validation. Zero-loaded Just chat does not silently gain a collection scope; multi-collection routing retains its existing separate paths. Refusals distinguish unbound wording, missing explicit fields and native source conflicts. Navigation is not relabeled as a supported fact.

## Complete wording for hours, roles and prices

[Shipped #276](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/276)
merged at `13361738caeeb7f440c9c77b30e2beab8359b1b9` and adds complete forms for eligible body fields. “At what hour does Alder Hall
open?” requests its explicit opening time. “When can I visit Alder Hall?”
requires both listed opening and closing times on one eligible page. Competing
admission, visiting, public, service, telephone, staff or booking schedules
can prevent a rewrite. The listed times convey no admission permission.

“Who was the architect of Alder Hall?” requires an explicit Architect field.
“Who designed Alder Hall?” may use that field when there is no other plausible
declared design or construction role. Explicit Designer questions require an
explicit Designer field. Director, owner and operator never substitute for
these roles. “How much for kids at Alder Hall?” requests Child ticket price.
“How much are adult tickets at Alder Hall?” requests Adult ticket price.
Competing declared prices for the same age category can prevent a rewrite.
Family, student, residence, membership, date and sale conditions do not become
ordinary child or adult prices. Exact native citations decide what can be
returned. Missing proof yields withholding or ambiguity, as appropriate.

The new forms use finite syntax and the current eligible Name binding. They
require a prose-admitting profile and do not enable further Sunday spellings.
A complete single opening or closing answer can use the same existing Sunday
anchor policy. A role, price or two-field hours answer cannot seed it.
See the [declared forms and proof policy](../handoff/betty/wording-coverage-01/POLICY.md).

## Sunday follow-ups in one selected chat

Ask “When does Riverside Museum open?” in one selected collection, then
“And on Sundays?” in the same chat. The reply shows the expanded question.
An explicit, eligible Sunday opening field must support the new answer. A
missing Sunday field yields a refusal. When the follow-up binding is valid,
competing Sunday values retain the native conflict evidence.
The same forms work for closing time. The previous answer never supplies the
Sunday value or its evidence.

The binding lasts for the next turn only. A greeting, topic switch, reset,
saved chat resume, collection or profile change, or a source-state change
requires another full question. The feature uses no model and provides no
durable memory or multi-collection inference. Strict Ask remains stateless.
See the [API contract](../JAVASCRIPT-API.md#bounded-sunday-follow-ups-in-selected-chat).

The origin must establish one eligible subject/field with the required source
bindings. Mentioning the same place on multiple pages does not itself establish
that binding. If matching Sunday records differ from the pinned origin, the
fragment can withhold even when a full explicit Sunday question can expose a
native conflict. Ask that full question; the follow-up never chooses a page to
bypass an unresolved binding.

## Delivery profiles and entry points

Body-name interpretation requires a profile with prose admission. The normal
native reader and human interface default to `internal`; the MCP server
instead defaults to `external`. That default sets `prose=False`, disabling the
finite body-Name rewrite and preventing a new Sunday follow-up anchor. A
complete question can still be supported through an existing native route;
external delivery does not disable every answer. Depth, sealed delivery flags
and source eligibility apply separately.

The [MCP host configuration](MCP_AGENT.md#profiles-and-conversation-coverage)
shows how the owner can explicitly select `--profile internal` when that
serving policy is intended. Tool requests cannot change it. Internal enables
this interpretation path; it does not broaden the declared question grammar
or authorize unsupported values. Record the profile when reporting coverage,
so an internal chat example is not presented as an external-default guarantee.

## Historical qualification

The original external wrapper and its 35/36 tuned and 20/23 supplied-held-out results remain in [Al review#269](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/269). The known withdrawn-page false ambiguity is retained. [The #271 development record](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/271) separates the unchanged native baseline, prospective policy, visible same-operator batch of 24 and subsequent candidate qualification. At tested runtime `19f124209b07b3676ebc718639b86014fbd8afc8`, the historical qualification passed 35/36 original, 23/23 supplied and 24/24 exposed replay cases. The 57 focused checks and 109 existing checks also passed. These batches are not blinded or independent. Original misses and separate corrections remain in the [full result](../handoff/betty/conversation-rewrite-01/RESULTS.md); final reporting-head CI is a separate PR receipt.

[Assignment](../handoff/al-notes/0085-bounded-conversation-rewrite.md) · [Current status](CURRENT_STATUS.md) · [Source limits](MPLPB.md#answers-and-their-limits)
