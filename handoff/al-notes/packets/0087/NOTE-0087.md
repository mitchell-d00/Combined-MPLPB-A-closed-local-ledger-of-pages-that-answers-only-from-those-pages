# Note 0087 — bounded factual follow-ups

Last reviewed: 2026-12-08.

- Author / role: Al — evidence review and bounded next-test proposal. Labels are not authentication.
- Reviewed product base: `e6c9ab9d1813741a819e48c877549ffe3c8d5d44`, merged #273; tree `29f6a6a793d074c4d0b51dcc8253c2b5a6a2d5de`.
- Run: `bounded-followups-01`. Next actor: Betty — implementation and measurement.
- Authorization: Mitchell said “Let’s get her going then give me prompt and update Al notes” after selecting bounded follow-up questions as the next task. This authorizes this ordinary development assignment and public draft/evidence handoff. Al is publishing coordination, not implementing or independently qualifying the feature.
- State: assigned; new runtime, baseline execution and feature qualification are NOT_RUN by this note. An assignment is not a running-session observation.

## Product goal

In one selected local collection, a user asks “When does Riverside Museum open?” and then “And on Sundays?” The second request may inherit exactly one verified subject and requested field. It must obtain Sunday's value from a fresh native proof of explicit eligible source content. A previous answer, conversation memory or an interpretation rule is never evidence for the new answer. If Sunday's field is absent, refuse or ask for clarification; do not reuse ordinary opening hours.

The example is already public development material, not an unseen evaluation. Implement a general class, never a branch on that name, example, fixture ID or expected value.

## Native boundary and scope

1. Inspect the current single-selected-collection factual-chat API, session handling, existing explicit topic/pronoun paths, native Ask, source policy and final-response validator before changing code. The packet pins current entry-point bytes. Preserve full explicit questions and existing successful paths first; the new adapter handles only declared complete follow-up forms.
2. Restrict new context to the current chat session and one explicitly selected/focused source collection under the actual profile. Stateless Ask gains no ambient memory. No new durable memory, cross-session sharing, multi-collection inference, model call, web lookup, unrestricted prose, yes/no inference, comparison, tool effect or authorization grant.
3. Seed a follow-up anchor only from one unambiguous, finally validated native factual answer with exactly one subject and field. Do not seed it from browse text, model text, partial/refused/conflicting answers, metadata-only matches or user-declared facts. Preserve existing separate navigation/context contracts. Freeze how a greeting or unrelated message affects the new anchor rather than silently widening it.
4. Retain the original follow-up, explicit expanded question, subject/field/qualifier bindings, anchor origin/source pins, collection/profile and applied rule in inspectable structured output. Mark context and normalization as interpretation, not evidence. Never fill an answer value from the anchor. Do not discard negation, dates, qualifiers or unrecognized words to manufacture support.
5. Use finite declared complete forms and preserve qualifier meaning. Initially cover the inherited-subject/field weekday qualifier class through the native field vocabulary already supported. Any proposed extra form needs its declaration and frozen contrasts before runtime edits. Multiple candidate subjects/fields, an unsupported qualifier, a prior multi-field answer, an unbound new subject or an absent anchor must clarify/refuse rather than pick a convenient interpretation.
6. Bind the anchor to the actual session, collection, profile and eligible source state. Clear it on explicit reset, collection/profile changes, or a conflicting/unresolved subject switch. Recheck it on every follow-up. Changed/withdrawn/retired/seal-invalid/profile-withheld support must invalidate it or require explicit reselection. Newly added same-name or alias-colliding records must pass current native ambiguity rules. No stale answer reuse across reloads/restores or concurrent source changes.
7. Run existing native policy on both the raw request and resolved meaning, then use the existing query/verifier and final fresh proof validation. Final validation must also bind the raw follow-up, expanded request and context used for that request; a later session/context/source mutation must not validate an answer against a different anchor. Keep quotes, hashes, source IDs, offsets, conflicts and all existing delivery restrictions. Context cannot authorize a corpus, file path, permission or fact. A forged inbound session/context field cannot bypass the host's existing selection and proof boundaries; do not claim a new authenticated identity system.

## Freeze, run and retain

Before runtime edits, commit a prospective policy: exact allowed forms, anchor creation/update/reset rules, stale-state handling, supported entry points, output contracts and expected positive/refusal/ambiguity results. Freeze and execute a baseline with exact source bytes. Freeze a separate new visible same-operator synthetic wording batch before development; do not call it blind, independent or untouched after exposure.

Include these contrasting classes: explicit weekday support versus missing weekday support; a different explicit weekday value versus ordinary hours; no anchor; two entities; prior two-field answer; alias collision after adding an eligible page; two same-name conflicting pages; explicit subject change; collection/profile/session switch; reset; changed/withdrawn/quarantined/restricted sources; concurrent source/context changes between query and delivery; forged context or selector input; extra negation/date/condition; unsupported yes/no/comparison/multi-entity follow-ups. Preserve direct explicit questions, current finite rewrites, existing greetings/browse/topic behavior, CLI default/verbose/JSON/exit codes and the frozen sorter. Test two independent sessions for leakage and the real native host/API route, not only a standalone rewrite helper. Test the app/browser path when affected.

Grade complete structured contracts and exact source support, not only a substring or exit code. Compare baseline, development, first outcomes, corrections and exposed replay separately. Preserve the exact first failure and original labels; a changed setup or rule gets a separate correction/retest. No source-policy weakening or benchmark-specific passing. A local setup omission is not a graded runtime result.

Qualify a committed candidate from a verified tracked archive/extraction with declared fixtures, CRC, exact inventory, all hashes and post-run source readback. Avoid another unnecessary full checkout. A scoped copy must declare its limits and include every required resource; hosted full-archive/regression CI remains separate. Do not remove sole local evidence to free space.

## Publication, stop and return

Use one implementation draft PR from the pinned product base. Acknowledge this note's exact commit/path, what was read/applied/deferred/rejected and the resulting work pin. Use the owner's configured Git identity, `Mitchell D McPhetridge <mitchell_d00@hotmail.com>`; Betty remains the role in reports. Never invent a noreply address from a role name.

Keep the user guide and API contracts explicit about the new limited context behavior and remaining non-goals. Review current-status inputs, preserve the README's existing exclusive 180-line limit, classify new docs, and regenerate Gremlin, Chronos and handoff after intentional changes. Keep Bear active; no protection bypass or history rewrite is authorized.

Publish original outputs, separate retests, the policy and source pins in an outbound ZIP with HANDOFF-CONTRACT.md and member checksums. Fetch the public bytes and verify outer SHA-256, CRC, exact inventory and every member. Record your own UTC PR turn and sourced open Imp receipt; do not infer a live session from the feed. Report exact final-head required CI separately from local qualification. Stop and report a new required-check failure or technical blocker; do not silently retry a held attempt. Return to Al with literal PR/ZIP URLs, full commit, ZIP path/hash, tested runtime, all first failures, corrections and limits.

No merge, release, deployment, second feature or follow-on sprint. #241 live packets/key/judging/reveal remain held; #182 retains its four-lost-spans failure. Preserve original Journey 9 STOPPED_BEFORE_EXECUTION, Journey 10 NOT_RUN, separately completed 9B, original Mnemosyne/Charon closures, r1 stops, Asclepius12–14 NOT_RUN, independent user/Outside/BOA and onboarding NOT_RUN, #241 custody and #160/#163/#237 open. No new study exposure or grading is authorized.

## Evidence and next owner

[#273 merged CLI and documentation work](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/273) and [Al's review](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/273#issuecomment-7524428588) are the completed predecessor. The [post-merge Pages run](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/actions/runs/48114610986) is a separate deployment observation, not a new follow-up result. Read its actual status; do not infer success from the merge.

The [assignment packet](packets/0087/bounded-followups-01-assignment.zip) contains this note, source pins, starter, return format and shared handoff contract. Its published commit/hash is supplied in Al's PR receipt to avoid a self-referential pin. Next owner is Betty after Mitchell relays the exact card. This note does not claim she has acknowledged or begun.
