# Note 0087 prospective follow-up policy

Frozen for development at the source of this policy commit. The baseline source
is merged #273 at `e6c9ab9d1813741a819e48c877549ffe3c8d5d44`. The visible fresh
batch was written by the implementing operator before runtime edits and is
exposed on replay. It is neither blinded nor independent.

- Scope is the host's existing factual chat route in one selected collection.
  Browser and JavaScript callers use the same host path and session key. Raw
  request fields cannot specify a follow-up anchor, field, entity or evidence.
  The native host validates the registered corpus and profile as before.
- Accept only the whole forms “And on Sunday?”, “And on Sundays?”, “On Sunday?”
  and “On Sundays?”, case-insensitively, with optional final question mark and
  horizontal spaces between words. No other day, date, negation, condition,
  comparison, subject fragment or punctuation is removed or interpreted.
  A weekday-fragment attempt outside these forms clarifies. Ordinary complete
  questions and existing command, greeting, topic and navigation paths keep
  their native handling. No yes/no or comparison behavior is added.
- Seed only after the final native validator checks a direct supported factual
  answer. Require one complete, uniquely declared body Name and one proven
  ordinary opening or closing field, as bound by the existing finite rewrite
  rules. Every bound record must supply verified body-field citations for the
  supported answer. Initial scope bounds names to 240 characters made from
  words of ASCII letters or digits separated by single spaces.
- Maintain at most one live anchor per actual session. A turn consumes its
  anchor, including greetings, topic changes, refusals and successful
  follow-ups. Only a new eligible direct answer seeds a replacement.
  Scope/profile changes, reset, session resume or host restart discard the
  live anchor. A transcript can display a historical interpretation but never
  recreates a live anchor. No cross-session or durable anchor state.
- Recheck the original full question's native binding and eligible snapshot
  before using it. Any changed source state requires reselecting with a full
  question, including additions, alias collisions, withdrawal, quarantine and
  restrictions. If current records have the same verified Name, the native
  expanded field route must still expose competing values. Conflicting or
  partial origin answers cannot seed. This initial policy deliberately clears
  on unrelated snapshot changes as well.
- Expand to “When does [Name] open on Sundays?” or “When does [Name] close on
  Sundays?” Run source policy on the raw fragment and the resolved request.
  Require the same complete current entity and record binding for the
  resolved field. Native Ask then decides the exact Sunday body field, fresh
  citations, missing support, conflicts and restrictions. Require proof of
  the actual Sunday field. Never transfer an answer value or a citation from
  the origin. Conflicts retain the native competing proof, when available.
- The visible reply identifies the expanded question. Structured output
  retains the raw wording, expanded question, rule, subject, ordinary and
  qualified field, qualifier, scope and origin pins. The metadata describes
  interpretation. It is never evidence or permission. When final validation
  cannot confirm live origin, question or source state, remove stale bindings
  and evidence and return a bounded refusal.
- Final delivery repeats binding and raw/resolved policy checks and compares a
  fresh native contract, displayed text, source scope and the actual host
  session context with the request that produced the tentative answer.
  Mutation during query/delivery must not validate against another anchor.
- The frozen baseline includes supported explicit questions and standalone
  stateless Ask; it anticipates no new follow-up outcomes. The visible batch
  uses new synthetic Names and wording. Check kind, interpretation, policy,
  exact eligible quote and offsets, no fallback from a missing Sunday field,
  session isolation, source changes, conflicting evidence, forgery and context
  resets. Development adds deterministic query/delivery race contrasts on the
  same real HTTP handler. Preserve all first responses and separate retests.
