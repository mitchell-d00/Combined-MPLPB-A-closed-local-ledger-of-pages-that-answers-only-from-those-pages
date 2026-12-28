# Language rules round 02: roles, dates, counts and locations

Last reviewed: 2026-12-28.

Mitchell D. McPhetridge authorized continuing the same MPLPB feature PR for one
later merge. Continuing Al implements this round; no fresh reviewer, additional
AI participant or external framework implementation is claimed. All examples
are constructed source text, including cryptid, wildlife and person names.

## Frozen comparison and general mechanism

The first observation/habitation implementation at
`9e3e3137985ac51abc7263cd7715939de2f9bc35` did not compile actor/date/count
questions or read several active/attributed/coordinated source forms. The new
rules compile a complete question into a relationship and projection, then
independently reread native eligible source bytes. Subject strings do not select
runtime cases. A single checked assertion can serve multiple question classes.

The 196 visible case inputs, baseline and extended grader were committed at
`5cb8b0baa` before v2 edits. FREEZE.json retains their hashes. The generator
remained local at that time; GENERATOR_CUSTODY.json records that omission and its
subsequently verified byte-identical regeneration. Do not call it a fully
precommitted generator protocol. No held source/key was opened or changed.

| Checkpoint | Passed / cases | Missed expected supported answers | False support in this matrix |
| --- | --- | --- | --- |
| Original native baseline | 84 / 196 | 100 / 112 | 0 / 84 required withholds |
| First v2 candidate | 196 / 196 | 0 / 112 | 0 / 84 |
| Repaired v2 candidate | 196 / 196 | 0 / 112 | 0 / 84 |

Twelve baseline cases already had supported outputs but failed the newly
required projection metadata; the other 100 misses withheld. COHORTS.json gives
per-structural-family denominators and support/refusal outcomes, not a causal
estimate. Source forms/projections and four repeated subject strings are
correlated cases, not independent people or replications.

## Failures after the first matrix pass

The initial twelve additional regression methods included differently worded
contrasts. Five failed on the first v2 implementation, despite 196/196 above:

- An event reporter was mistaken for its observer because the noun “sighting”
  matched a test intended for the verb complement. Only an explicit self-
  observation complement now fills both roles.
- An unresolved actor pronoun was treated as an identified actor. Unbound actor
  pronouns leave this bounded clause unresolved.
- An auxiliary word was absorbed into an actor name. Actor validation and the
  finite active-verb grammar now reject that malformed construction.
- A pronoun after a sentence naming both observer and subject was resolved to
  the subject without establishing a unique antecedent. It now remains unresolved.
- Partial per-statement counts had a misleading “count_total” display label.
  They now say source-stated counts and explicitly withhold a combined total.

FIRST_ADVERSE_TESTS.log, first-candidate-source/ and its source receipt retain the
original failures and reproducible source overlay. No case expectation was
changed to make a repair pass. The initial repaired37-test run passed. Two later alias/reference probes then
found that unparsed source wording could be silently dropped when it used a
known alias or an adjacent pronoun instead of repeating the literal subject.
Those failures and second-candidate-source/ retain the pre-repair behavior.
Unresolved clauses now keep those explicit subject bindings and share the same
proof budget. One final display probe found that “allegedly” survived native
metadata and citations but was absent from projected answer text. Its original
result, failing test and exact source overlay are retained separately; projected
text now repeats that source qualification. The approximate-count class probe then found that around/roughly/nearly/under
could be absorbed into a location name before an exact count. Those original
false-support outputs and their source overlay are retained; recognized count
approximation operators now prevent that interpretation. Nine adverse failure
classes were repaired separately from the matrix score. The final41
comprehension tests and114 focused tests passed; those counts overlap both matrices. A first focused test
command named a nonexistent budget module; its setup error is retained beside
the corrected command, not counted as a native rule failure or a pass.

## What the checked rules now establish

- Observer and reporter are separate fields. “Mira saw ...” identifies the
  observer. A passive “by Mira” identifies the observer, not a reporter. An
  attributed “Iris reported that Mira saw ...” keeps both roles and cites the
  whole original sentence. A report of a sighting alone does not identify an
  observer. Only one explicit reporting layer is recognized.
- Explicit observation ISO dates remain distinct from page publication dates.
  Missing actor/date fields prevent a complete projected answer. Negative
  reports and negated observation content never become positive observations.
- Exact once/twice, integers and English one-through-twelve count forms can be
  retained as source statements. Approximation does not become an exact count.
  A requested total requires one distinct explicit count statement; potentially
  overlapping accounts are not summed. Independent event count stays null.
- Repeated explicit prepositions can introduce multiple locations in one clause,
  charged as one source witness and counted as one distinct statement. Ambiguous
  trailing dates/counts/actors on that coordination are withheld. Conjunctions
  without explicit repeated prepositions are not split into invented names.
- Inhabits and said-to-live retain asserted versus reported habitation.
  A sighting still does not prove residence, actual existence or objective truth.

All projections use the unchanged original-question policy check, native source
state checks and shared citation/diagnostic budget. A plan with a forged
projection cannot certify itself. Changed state discards roles, values and claims.

## Client checks and remaining qualification

The real JavaScript API/native Python bridge passed its parity suite, including
four new observer/reporter/date/count queries and the earlier two location/
habitation queries, with retained top-level citations. Existing UI-script,
browser transport and fixture-network crawler checks passed. These checks do
not render a browser or qualify an iPad, WebKit, installed wheel, archive or
live deployment. Full exact-head repository/archive/browser qualification is
still required before merge. The earlier local disk-space extraction blocker
remains in round01; no passing full archive is inferred from a component packet.

Earlier round01 inputs, first failures and historical stress scores remain
unchanged. On v2 the same original 124-case matrix passes through the regression
test. This round expands finite English reading rules; it does not establish
general reading comprehension, arbitrary references, languages, dates or logic.
