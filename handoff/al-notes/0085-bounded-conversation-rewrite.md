# Note 0085 — bounded conversation rewriting, first implementation

Last reviewed: 2026-12-08.

Run: conversation-rewrite-01. Role: Betty — implementation and measurement.
Authorization: M said “Let’s do that” after Al's reviewed cleanup/conversation roadmap. Ordinary development with direct repository handoff; no blind reader/judge relay.

## Goal and scope

Implement a bounded deterministic question-rewrite layer that proposes an exact native-reader question, with original question, rewrite and reason inspectable. Route supported factual questions in the existing native chat path through the same strict reader rather than returning a dictionary definition or excerpts as a factual answer. Use finite declared phrasings and names/field labels from natively eligible records. Normalization and aliases are not evidence; source values, eligibility, conflict, citations and final support belong to the unchanged strict verifier.

Preserve native successful paths first. Resolve aliases only when they identify exactly one eligible entity in the actual profile and source state. Match the complete question and preserve entity, field, qualifiers, negation, dates and requested scope. If meaning or binding is unresolved, pass the original question unchanged or return an explicitly labeled interpretation failure. Do not drop unmatched words to obtain a positive. Do not infer missing yes/no facts, compare unsupported values, guess a topic or add an external model call. Retain existing browse/greeting behavior as distinctly labeled navigation.

Stage1 is stateless question interpretation and strict factual routing. Pronoun-follow-up memory, unrestricted prose answering, new yes/no/comparison inference and model-assisted rewrites require separate future work; do not claim them now. Small typo/filler handling may be included only under explicit frozen rules and meaning-preservation controls. Changing CLI default verbosity, packaging, public package publication and evidence migration are separate jobs.

## Required retained baseline

Review Al packet in #269, exact commit283c34a26b60e304e4da2471634f220dc8a6ddb1 and ZIP SHA256f1ad5431bdcee87653d89f96ca1f1874fe791d11f2ead4789379440d8d468941. Original external ZIP included here remains byte-identical, SHA256169e0210174ad21224be83af38512f0d7cbb806bd4b48221bb706f5646e0c7b0. Its35/36 tuned and20/23 supplied-held-out outcomes reproduced on main292e643; these are now exposed development material, not independent unseen tests. Preserve all first scores and outputs.

Fresh known defect: withdraw conflicting DOC-0004 in a copy of ledgerF. Wrapper prints AMBIGUOUS although its own checks supportDOC-0001 and refuse withdrawnDOC-0004. Fix the class: evaluate native eligibility and structured support before any conflict judgment. Withdrawn/retired/seal-failed records cannot create a lexical conflict or disambiguating alias authority. Genuine eligible contradictions still withhold; identical-value duplicates must follow the existing native contract.

## Freeze before implementation

Inspect repository, acknowledge this exact assignment and reviewed API/role contracts. Pin the existing chat/ask entry points, source/profile eligibility and contracts. Freeze a concrete plan, declared vocabulary/template policy and expected positive/refusal/ambiguity contracts before changing runtime. Include the known baseline failure; aliases colliding after an added entity; withdrawn/retired/changed/seal-invalid pages; profile restrictions; same-name records; missing fields; altered qualifiers/dates/negation; unsupported comparisons; multi-entity and compound questions; source-only citation proof; unchanged raw source bytes; no external calls; and existing browse/greeting behavior.

Freeze a separate fresh synthetic wording batch before implementation; explicitly same-operator and visible, never independent or blinded. Keep original36, supplied23, development contrasts and fresh batch reported separately. Evaluate complete structured outputs and exact citations, not merely exit0 plus a value substring. Preserve all previous valid contract outcomes and original source restrictions. No case-ID/fixture-name/runtime answer-key branches.

Use a committed tracked candidate archive/extraction for qualification with exact manifest/CRC/hashes and all declared test inputs. Because the existing full checkout is3.4GB and scratch is limited, reuse the clean published Betty9B checkout on a new branch, retaining its old branch/commits. Do not create another full clone or delete retained evidence. A scoped archive must declare its tested scope and include all fixtures; required hosted full-archive/regression checks are still mandatory. Preserve any first setup failure, distinguish an invalid setup attempt from a graded run, and freeze a separate correction/retest when needed.

## Publication and gates

One implementation draft PR, source/evidence/first outcomes/retests/limits, current status and explicit docs review. Refresh the new current-status review record after actually reviewing changed product inputs; do not bypass the gate. Regenerate handoff, Gremlin and Chronos before every pushed qualification/reporting head. Final runtime bytes must match the tested pin, or freeze and test the changed candidate separately.

Publish an outbound evidence ZIP with this HANDOFF-CONTRACT.md, a complete member manifest, original outputs and next-recipient format. Fetch published bytes, verify outer SHA/CRC/exact inventory/all member hashes, record your own observed-UTC PR turn and open Imp receipt. Check final-head requiredCI; a previous pin's pass does not cover later source. Stop and report any new required-check failure rather than silently rerunning or broadening. Return a literal pinned review card to Al/M.

No merge, release, deployment, Journey10, next task or follow-on batch. Keep#241 held; preserve#182's original lost-four-spans failure. Original Journey9 stop, original Mnemosyne/Charon closures, r1 stops, Asclepius12–14 and independent user/Outside/BOA NOT_RUN, and#160/#163/#237 open remain. No live subject/key/judging/reveal exposure.
