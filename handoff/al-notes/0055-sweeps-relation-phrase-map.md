# Al Note 0055 — Sweeps and Xaman Ek

Last reviewed: 2026-12-01.

Mitchell named **Sweeps** for the Shamash series on ordinary ways of asking
about times, dates, places and related facts. **Xaman Ek** is the proposed map
of question phrases and the relations they request. Start with the
visitor-entry wording Billy found. Use the wider examples to test which
question shapes can share a rule and which source statements supply the
requested relation.

## Sweeps-01 · Visitor entry

**Question.** Can “From what time can visitors enter [place]?” reach the
existing admission proof while keeping the difference between a venue’s
opening time and its visitor admission hours?

Use released Shamash at `bd1a1f96568f5066b9d420b16461389cd59c5e7e` as the
reviewed reference. Verify the current native package and browser revision
before freezing the sprint. Billy’s Outside result stays **7/8** under his
original scoring. The released CLI already recognizes “When can I enter?”
and verifies explicit admission hours. Billy’s wording still stops at
`interpretation_unsupported` with that same proof present. [Outside result][billy]

1. Freeze a paired opening-only and explicit-admission packet before editing.
   Include Billy’s wording, a second venue or park, the already supported
   admission phrasing, exact source spans, and expected diagnostics. A record
   can say it opens at `08:40` and admits ticketed visitors from `10:00`.
2. Route a bounded family of entry-start questions to the existing admission
   verifier. Require the explicit admission start and its conditions, with
   exact citations to the eligible passage. The opening-only case should
   reach a claim-free evidence withhold. Preserve the original question for
   eligibility and preserve weekday, ticket, time zone, and reference
   qualifiers wherever the question carries them.
3. Contrast a park’s gate-opening time, a building’s opening time, a ticketless
   request, conflicting or withdrawn admission, and a different named place.
   Replay the original Horae admission, admission-fee, and opening-time
   contracts. Require zero unsupported completions and zero new execution
   failures. The first gate is exact citation and diagnostic parity across
   the CLI and browser paths for this scoped repair.
4. Treat Billy’s packet and these development examples as consumed before
   opening a separately frozen fresh packet. Stop the draft at the first
   measured result or exact blocker. Record the first returns, pins, hashes,
   and verified resume command in the Betty Note. Qualifying product changes
   get the existing archive-first and Pages readback checks.

## Xaman Ek · The Sweeps synonym map

Compare the existing [SQLite synonym graph][synonyms], exact-field aliases,
and ordinary question frames. The useful shared step is to bind a subject,
a requested relation, and its qualifiers from a whole question. A phrase map
such as “what’s the address of” and “what address is [place] at” can propose an
address relation. Keep the original wording and route the proposal to the
appropriate native verifier. A shared word or number can point toward a field.
Support requires the currently eligible source to establish the relation.

Record each proposed entry with its phrase, bounded subject and relation,
required qualifiers, existing verifier, one positive example, and one close
contrast. Keep mappings directional when the reverse phrasing would expand the
claim. Ambiguity or incomplete binding should stay visible in the trace.

| Seam | Positive witness | Close contrast |
| --- | --- | --- |
| Park and venue hours | A named park or gate opens at a stated time, with the day or season preserved | The venue opens earlier than public admission, or a side gate has different hours |
| Scheduled actions | “We open presents at 8 a.m.” supports the time of that planned action | The party’s start time or the location’s opening time |
| Address and street | A named venue is explicitly at `8 Elm Street` in the stated town, with unit or direction preserved when needed | The street without its number, a former address, or the same number appearing as a time |
| Tune-in and program schedules | A named broadcast starts at the stated local time on the stated date or days | Channel 8, a rerun, or the date the episode became available to stream |
| TV seasons and release dates | The record states the total season count, or the release date of a specified season | A season or episode number alone, a scheduled premiere, or the release date of another season |
| Appointments | A named appointment is confirmed for the stated date and time | A requested slot, arrival or check-in instructions, or a booking reference number |
| Rescheduling and replanning | A named appointment or event was moved from the old slot to a stated new slot, with the new status explicit | A suggestion to move it, a canceled slot, or a new plan whose execution remains unresolved |

For each seam record the first stop: interpretation, source binding, or proof.
Prefer reuse where the existing verifier can establish the relation. A relation
with a missing verifier gets its own test and stopping point. Freeze a separate
comparison before promoting a shared rule beyond the visitor-entry repair.

## Read-only preflight

In a fresh ledger on the published CLI, “What time does Maple Park open?”
returned its exact `08:00` opening time and “When can I enter Maple Park?”
returned explicit ticketed admission hours. The gate-specific wording and
Billy-style entry-start wording stopped at `interpretation_unsupported`.
The explicit address wording stopped at `evidence_not_established`, while
“Where is Maple Park?” reached `compound_field_incomplete`. The presents
and radio tune-in probes returned `documentary_assertion_not_established`.
The TV season-count question stopped at `interpretation_unsupported` and
the season release and premiere probes returned
`documentary_assertion_not_established`. These are inspected diagnostic
inputs. The Sweeps comparisons and appointment probes remain `NOT_RUN`.

[billy]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/34a182b075a767a1612ee4e18c28d716d5f08d42/handoff/al-notes/0054-billy-outside-shamash-cli.md
[synonyms]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/bd1a1f96568f5066b9d420b16461389cd59c5e7e/docs/SYNONYM_GRAPH.md
