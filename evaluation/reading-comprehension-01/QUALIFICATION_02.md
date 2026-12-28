# Comprehension revision 02 and qualification record

Last reviewed: 2026-12-28.

The first component source and packet remain at
`a7bcc20e10e876ff9a0d032fc070a5420b6a0999`. REPORT.md and its original 104-test
statement describe that earlier checkpoint; they are not silently rewritten.

## Additional adverse findings and repairs

Additional visible post-freeze probes found gaps beyond the original 124 cases:

- “May not live” retained possible/negative fields but was rendered as a definite
  denial. Rendering now retains both uncertainty and polarity.
- “Reported to live” was labeled presumed. Reported habitation remains reported,
  including differently capitalized wording.
- A repeated-count phrase could leave a count word inside a location name.
  Unparsed/repeated count operators now leave the statement unresolved.
- Unresolved diagnostic quotes were outside the affirmative-claim budget. A
  1,000-character request exposed a 1,533-character unresolved sentence. Those
  diagnostic witnesses now share the same passage/character budget and withhold
  instead of returning oversized source text. The prior unpublished build is
  retained in the outgoing packet with its exact SHA-256.

The original probe outputs and their source pin remain in
`qualification-02/adverse-language-probes.json`. These were visible development
probes, not a held-out or independently judged sample. New regressions
retain those requirements without changing the old matrix or expectations.

The public JavaScript client probe then caught a separate integration defect:
the native composition had citations, but the UI adapter replaced the top-level
citation with an empty single-owner legacy citation. The adapter now preserves
contract-derived citations for supported compositions without a legacy owner.
This is a general composition presentation fix, not a cryptid-specific branch.
The first client assertion failure is retained beside its passing rerun.

## Checks actually completed

- 108 focused Python tests passed, including 25 new tests and the same overlapping
  frozen 124-case replay. REVISION_02_FINAL.json records 124/124 on unchanged
  CASES.json. Earlier 36/124, 80/124 and 124/124 checkpoints remain separate.
- The JavaScript API test ran against the real native Python bridge. Two new
  client queries checked distinct observation/habitation relations, locations,
  source-declared count, spatial relation, possible status, unknown independent
  event count and retained top-level citations. This is not a rendered browser
  or iPad/WebKit test.
- Existing UI-script, browser transport and crawler checks passed. The crawler
  uses fixture networking. An earlier restricted-sandbox JavaScript subprocess
  returned empty output; the unchanged test passed under the permitted process
  execution environment. Both logs remain separate from native rule findings.
- Documentation audit and source handoff checks have their own current receipts.
  The dependency map initially flagged drift after the source/evidence addition;
  map freshness must be restored before the final handoff check.

## Qualification that was not completed locally

The complete source ZIP for a7bcc20e1 passed CRC inspection. Extraction ran out
of Cloud workspace space before tests ran from it. Its exact SHA-256, size and
failure are retained in `qualification-02/local-archive-blocker.json`. Only the
task-generated incomplete extraction and reproducible ZIP were removed; the
committed source and evidence were retained. This is not a passing archive run.

A broad checkout Python run on the earlier candidate was interrupted after the
new language defects were demonstrated. Its stop receipt and log remain; no
full-suite pass is claimed. Continuing an old native run would not qualify the
corrected source. The 108 focused tests are not substituted for the complete
repository-required suite.

Hosted exact-head archive, wheel, complete regression, browser/WebAssembly,
merge and live deployment remain separate gates. Consult the actual PR checks
and source pin; neither this component record nor a successful packet upload
establishes those outcomes. No original cryptid/stress grade or study hold was
changed, and no real AI participants or model calls were added.
