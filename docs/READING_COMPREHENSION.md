# Reading comprehension: source-attributed relationships

Last reviewed: 2026-12-28.

Package role: the native strict reader. These are bounded English comprehension
classes, not a claim of general natural-language understanding.

## What the question asks

The reader compiles a complete supported question into a subject, relationship
and inventory operation. A subject name does not select a special code path.

| Question family | Meaning | Source requirement |
| --- | --- | --- |
| Where has Shore Walker been seen? | Reported observation locations | Explicit seen/sighted/observed/spotted statement or an attributed sighting report |
| Which locations have reported sightings of Shore Walker? | The same observation inventory | Same source requirement; different question wording does not change evidence |
| List sightings of Shore Walker by location with counts and details. | Location inventory with source details and counts | Exact statements, with dates, attribution and source-declared counts when supplied |
| Who saw Shore Walker? / Who reported seeing Shore Walker? | Observer versus reporter | Explicit source role; a report of an event does not identify its observer |
| When was Shore Walker seen? | Observation dates | Explicit valid ISO date on the observation, not a publication date |
| How many times has Shore Walker been seen? | Count stated by one source statement | An exact source count; multiple potentially overlapping statements leave the total unknown |
| List reported counts for Shore Walker by location. | Per-statement count inventory | Exact source counts, locations and citations without an aggregate sum |
| Where does Shore Walker live? | Stated habitation, including explicitly possible or presumed locations | A habitation assertion; a sighting does not establish it |
| What is the habitat of Shore Walker? | The same habitation family | A lives/resides/dwells assertion or an explicit habitat/residence declaration |

Names and locations in these examples are constructed. No real sighting,
habitation or existence of a cryptid is established by these examples.

## Reading rules

1. Preserve the complete original question for policy and final source checks.
   Extra unparsed conditions such as “before 1800” do not disappear.
2. Read currently eligible body text. Titles, topic labels and the question are
   not sources of answer facts. Quotes, conditional contexts and instructions
   retain the existing native scope exclusions.
3. Resolve a literal subject or a unique, explicit, source-local alias. One
   immediately adjacent pronoun may use a cited explicit subject witness.
   Unknown, competing and longer reference chains are not guessed. A clause
   naming an observer/reporter and a distinct subject has no unique adjacent
   antecedent for this rule.
4. Keep observation and habitation separate. Preserve reported, alleged,
   possible, presumed, negative and affirmative source wording. “Near” is not
   converted into “in”. ISO dates, observers and reporters remain attached to the
   statement they qualify. A passive “by” is an observer, not automatically
   a reporter. One explicit positive reporting layer can retain both roles. Past residence is not promoted into current residence.
5. Group the verified assertions by location and spatial relationship. All
   required alias, reference and negative witnesses share the existing passage
   and character budgets. Source changes discard both assertions and aggregates.

The independent native checker recompiles the question and rereads eligible
sources. The intent plan and parser proposals are never certificates by
themselves. Coordinates are character spans in the canonical body projection;
source hashes identify the native source records. They are not raw byte offsets.

## Counts and completeness

The output distinguishes **distinct report statements**, **source documents**
and **source-stated counts**. For example, “twice” supplies a source-stated count
of two. Equal wording across two pages is grouped with both citations; this
does not prove that the pages describe the same real-world event. Different
wording does not prove different events either.

A question projects locations, observers, reporters, dates or counts from the
same source-checked assertions. Missing requested fields leave a partial result,
not a successful empty answer. English one-through-twelve counts join once/twice
and numeric counts. A source total requires one distinct explicit statement;
separate account counts can be listed without summing. Repeated explicit
prepositions can introduce two locations in one statement. Ambiguous trailing
qualifiers on such coordination remain unresolved.

Consequently, `independent_event_count` stays null. Counts from potentially
overlapping accounts are not silently summed into a sighting total.

`inventory_complete` refers only to the current eligible bounded scan and
recognized reading grammar, not all observations in the world or general
corpus answerability. Relevant unparsed wording or unresolved references leave
a partial result. Opposed unqualified habitation assertions for the same place,
spatial relationship and date retain a conflict. Unknown facts do not become
zero counts or negative facts.

## Use and inspect

Use ordinary Strict Ask with an eligible collection, or the existing native API:

```python
from mplpb_answers.pipeline import answer_query
from mplpb_combined.reader import PROFILES

result = answer_query(collection_path, "Where has Shore Walker been seen?",
                      PROFILES["internal"])
print(result.contract["text"])
print(result.contract.get("reading_comprehension"))
```

The feature requires a prose-admitting profile and an unscoped current Strict
Ask request. Assisted reading and explicit field/record/history/graph selectors
keep their existing paths. At most 64 eligible records and 192,000 canonical
characters are scanned; the caller's smaller passage and output-character
budgets still apply. The present grammar is English, with literal Unicode
subject/location names. It does not translate languages, infer habitat from
sightings, authenticate testimony, resolve arbitrary pronouns, or establish an
exhaustive real-world census.

## Retained evidence

[Language round 02](../evaluation/reading-comprehension-02/REPORT.md) ·
[Earlier repairs and qualification](../evaluation/reading-comprehension-01/QUALIFICATION_02.md) ·
[Original round report](../evaluation/reading-comprehension-01/REPORT.md) ·
[Frozen fixtures](../evaluation/reading-comprehension-01/CASES.json) ·
[Regression tests](../tests/test_reading_comprehension.py).

These visible authored cases exercise reusable rules across cryptid, wildlife
and person names. They are development/regression evidence, not independent AI
participants or a new grade for an older cryptid/stress study. Historical cases,
keys, sources, refusals and scores remain unchanged.
