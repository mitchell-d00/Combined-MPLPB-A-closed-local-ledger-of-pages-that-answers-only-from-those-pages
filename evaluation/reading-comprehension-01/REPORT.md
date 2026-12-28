# Reading comprehension round 01

Last reviewed: 2026-12-28.

## Result and scope

Implemented a reusable native reading class for source-attributed observation
locations versus habitation/habitat/residence assertions. The same rules serve
arbitrary literal subjects; no runtime branch names Bunyip, Wampus cat, the
fixture actors, case IDs or answer keys. This is a bounded source-reading
component change, not general comprehension or a whole-system score.

## Original and later evidence

- Baseline native source: `f6a9946460ac1b2e4e0a2c90971614032c8b439c`.
- The 124 constructed public fixtures and baseline were frozen before engine
  edits in commit `5e802e974b30f9e7ed91c3d47c72cbb8c5838b83`.
  CASES.json SHA-256:
  `7f29ad5e7d5de10c683b8f5d9978e5cb036dd5d67abb14718eeaa16c18bfcadd`.
- Baseline: 36/124 checks passed; 88 failed. These are the new class-specific
  expectations, not a replacement grade for earlier cryptid or stress studies.
- First candidate: 80/124. Its 44 failures exposed greedy subject binding and
  grammar precedence that swallowed modality or list suffixes. The result and
  code hashes remain in FIRST_CANDIDATE.json. The exact intermediate source was
  not committed; that first receipt alone does not make the intermediate source
  fully replayable. Baseline and final source pins are separately reproducible.
- Repaired candidate: 124/124. FINAL_CANDIDATE.json repeats the same sealed
  inputs after additional noun-frame and source-qualification controls; it is
  not an independent sample. No source, key or expectation was relabeled.
- Focused regressions: 104 tests passed, including 21 new tests, the frozen
  matrix replay, source/ownership policies, documentary scope and citation-budget
  controls. The matrix overlaps these tests; totals must not be added as
  independent observations.
- Actual native CLI returns were checked for one observation question and one
  habitation question against the same constructed source. They returned the
  observation and possible habitat separately. See cli-smoke.json.
- New model calls: zero. This is same-operator, visible development evidence,
  not an independent AI-user evaluation or held-out-language experiment.

The original test-driver import error, reused fixture ID error and missing
sparse-checkout ownership fixture remain in development-errors/. The driver was
corrected and the unchanged omitted fixture restored. The complete repository
was subsequently materialized for handoff/archive checks; these are setup/test
errors, separate from the first 80/124 engine result. The first CLI probe used
`python -m mplpb_combined`, the unchanged legacy retrieval interface, and did not
exercise comprehension. The first supported-CLI fixture also used an “example”
heading, which the existing hypothetical-context guard correctly excluded.
Those returns remain under development-errors/. The corrected neutral fixture
and `python -m mplpb_answers ask` smoke assert the typed relation and location,
not just a zero exit code. No native context restriction was loosened.

## What the rules preserve

The complete question compiles into a subject, requested relationship and
source-attributed inventory operation. A separate native checker rereads eligible
source bytes and rederives the proof. Source-local aliases and one adjacent
reference carry their own citations. Modality, source qualification, polarity,
reporter, ISO date, spatial relationship and source-stated counts remain attached
to each assertion. A sighting never establishes habitation, or vice versa.

Exact repeated wording retains all cited sources without becoming multiple
independent sightings. Distinct statement count, source document count and
source-declared count remain separate. Independent event count remains null.
Opposed unqualified habitation assertions are a source-level conflict; undated
assertions do not establish contemporaneous historical contradiction.

Source changes clear assertions and aggregates. Alias/reference/negative proof
witnesses consume the same passage budget as the answer. Unparsed relevant
wording, ambiguous references and exhausted scan or proof budgets withhold
completion rather than discard difficult material.

## Reproduce and limits

```sh
python tools/reading_comprehension_replay.py --output new-replay.json
python -m unittest tests.test_reading_comprehension -v
```

The replay preserves outcomes even when some expectations fail; inspect its
failed count. The regression test asserts that the frozen matrix has zero
failures and that the original case/baseline seals still match.

English finite grammar; literal Unicode names; 64 eligible sources / 192,000
canonical characters and caller-specified proof budgets. No translation,
arbitrary coreference, world-truth verification, testimony authentication,
exhaustive event census or past-to-current habitation inference. Explicit
record/field/history/graph selectors and assisted mode retain their older paths.
This round leaves the previous 5,096-case replay, old cryptid studies, sources,
scores, unavailable private inputs and all held studies unchanged.

Full source ZIP, wheel, browser/WebAssembly, hosted CI, merge and deployment
qualification are separate receipts; none follows from the component results.
See the current PR and handoff for those statuses.
