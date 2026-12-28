# What the reader can do now

Last reviewed: 2026-12-28.

This page describes the ledger/reader
component. Nabu is the selectable catalog and guide; its broader modular system
also includes tools, methods, coordination and recovery. [Choose a route](../README.md#choose-a-route).

[Bounded source-attributed reading](READING_COMPREHENSION.md) separates observation from habitation and observer from reporter, and projects dates, locations and source counts. Uncertainty, reference witnesses and count scope remain explicit. The [current-main integration record](../evaluation/reading-comprehension-integration-01/REPORT.md) preserves the older-base qualification and its correction. These development results are separate from the December12 family measurements below.

## Working question families

Use a selected collection containing eligible source statements for the requested
fields. Names and values below are synthetic examples; replace them with those in
your own source. These examples describe the internal reader/human-interface path.

| What to ask | Example form | What the source must supply |
| --- | --- | --- |
| Observation or habitation | `Where has Shore Walker been seen?` / `Where does Shore Walker live?` | Explicit source statements of that relation; a sighting does not prove habitation |
| Observer or reporter | `Who saw Shore Walker?` / `Who reported seeing Shore Walker?` | The requested explicit role, with attribution and qualifiers retained |
| Observation date or count | `When was Shore Walker seen?` / `How many times has Shore Walker been seen?` | Explicit observation date or one exact source count; publication dates and overlapping totals are not inferred |
| A literal record field | `Tell me the custody location listed on record ARCH-91.` | The record identifier and eligible literal field; supported aliases can map to declared labels |
| Record status | `Where do things stand with record DOC-0001?` | One eligible literal Current Status declaration; competing declarations stop |
| Opening or closing time | `At what hour does Saffron Museum open?` / `Hey, when does the museum close?` | Eligible Name binding and explicit requested time |
| Both visiting hours | `When can I visit Saffron Museum?` | Opening time and Closing time on one bound eligible page; competing schedules can withhold |
| A named role | `Who is the director of Saffron Museum?` / `Who was the architect of Saffron Museum?` | The explicit requested role; `Who designed Saffron Museum?` can use Architect only without a competing design/construction role |
| Adult or child price | `How much for kids at Saffron Museum?` / `How much are adult tickets at Saffron Museum?` | The matching explicit age-category field, without silently dropping conditions |
| Next-turn Sunday time | Ask a supported single opening/closing question, then `And on Sundays?` in that chat | A valid one-turn anchor and fresh eligible Sunday field; the previous answer is not proof of the Sunday value |

[Complete forms and constraints](CONVERSATION_REWRITE.md) ·
[Record-field syntax](FIELD_QUESTION_NORMALIZATION.md) ·
[Source-field aliases](SOURCE_FIELD_ALIASES.md).

The result can be complete, partial, conflict or no supported answer. Complete
means every checked obligation has support; partial names what remains unresolved;
conflict keeps competing evidence; refusal means the proof path did not establish
the claim. It can reflect missing evidence, a policy restriction or unsupported
wording. Each supported claim still needs fresh eligible source bytes and exact
citations. A source statement does not independently establish outside-world truth.

## Checked on Saturday, December 12, 2026

Tested the source tree of public main
`0f52e1f3bbee92939a349334da08d27fef8375ca`. The checkout and main tree hashes
matched before execution. This documentation update changes no reader code.

| Check | Result | Meaning |
| --- | --- | --- |
| Known public field-question packet | 150/150 canonical and 750/750 paraphrases supported | All 900 positive answers matched their expected synthetic field/value; no errors or incorrect supported values |
| Withholding controls in that packet | 200/200 withheld | Missing records/fields, external policy and unsupported identity requests remained withheld |
| Focused software suite | 68 tests passed | Field forms, wording, status, compound budgets and Arachne boundaries/notices; individual tests include multiple contrasts |
| New visible museum diagnostic | 13/13 supported-style questions answered | Hours, roles and prices worked on a separately named synthetic source; this is a curated diagnostic, not a general accuracy sample |
| Next-turn Sunday chat | Correct explicit Sunday field returned | Fresh selected-chat proof; external-profile body-name control still withheld |
| Adjacent wording diagnostic | 0/7 nearby phrasings supported | Remaining recognition misses are retained, not counted as repaired |
| Unproved-qualification controls | 3/3 withheld | Saturday, before-renovation and after-5 qualifiers were not dropped |

[Report, raw outputs and reproducible evidence ZIP](../handoff/al/reader-capability-review-2026-12-12/REPORT.md).
The public packet is known development material. Its result measures those
structures, not a percentage of English, unseen prose or casual-user success.
No independent user study or comparative RAG/note-tool study was run here.

## If a natural question does not bind

The diagnostic source answered `When can I visit Saffron Museum?` but withheld
`What are Saffron Museum’s opening hours?`. It answered `How much for kids at
Saffron Museum?` but withheld `What does it cost to bring a child to Saffron
Museum?`. `Is Saffron Museum open on Sunday?` also withheld; use the supported
full Sunday opening/closing form or the valid next-turn follow-up. These are
remaining wording gaps, not evidence that the source lacks the listed values.
The evidence packet keeps all seven exact phrasings and outputs.

Try a supported full form, inspect the source, or use the explicit record/field
selector when appropriate. Selecting a field still passes source, policy, budget
and conflict checks. Extra dates, conditions, comparisons, open-ended yes/no
reasoning and durable conversation memory are not generally inferred. The MCP
server defaults to external delivery; body-name rewriting requires an owner-chosen
prose-admitting profile. [Profiles](MCP_AGENT.md#profiles-and-conversation-coverage).

Arachne can propose finite question families from eligible source structures.
Its map is interpretation, not an answer or an automatic extension of the reader
grammar. [Source-to-question mapping](ARACHNE.md).

## Read the repair chain as history and present capability

Keep the first failure at its tested pin, make the fix separately, repeat the
failed inputs, check regressions, pin the tested version and record what shipped.
Use the latest applicable result to describe what works now. The original 0/750
paraphrase result remains visible alongside the later repair and today's 750/750
replay; it is not today's result for that packet. The seven current wording misses
remain open. A later pass neither erases an earlier failure nor proves untested
cases. [Repair record](SYSTEM_REVIEW.md#follow-a-fix-and-its-regression-record).
