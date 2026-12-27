# Cryptid, Bunyip and BB expansion 01

Last reviewed: 2026-12-27.

This round extends the recovered historical programme with synthetic instances, layouts, composed wording and BB lifecycle controls. Both pinned native readers ran the first plan. A test-construction defect was then identified, preserved and corrected in a separately frozen follow-up. Native reader code and expected decisions stayed unchanged.

The result is useful bounded coverage: BB's field/citation and withholding controls held across the new records; Cryptid retains specific misses; Bunyip has substantial wording limits and exact-key disagreements. The record does not establish general-language accuracy or an advantage over ordinary AI assistance.

## Pins, custody and execution

- Archived native reader: `426791113348b259797223316f6ca2d6e6b7ccb8` (98 Python files).
- Modern native reader: `38231020084305c9c4b66344fe8a159150b2b739` (108 Python files).
- First public pre-run freeze: `86bd2b0b940defc3fd565f427badd4374744e8a4`.
- Fixture-only correction pre-run freeze: `1e01d65e782bbe35141742460fb244f44c9918db`.
- The separate completed recovery packet remains at `c9c02031054e452fca883c783b541daac0108470`, unchanged.

Both input ZIPs were published and fetched back with outer/member hashes verified before their respective answer runs. [ROUND_FREEZE.json](ROUND_FREEZE.json) and [the correction freeze](repair01/CORRECTION_FREEZE.json) preserve source, helper, key and lineage commitments. Keys remained outside the public input ZIPs and Cryptid workers. Known templates and deterministic preparation were visible to the same operator; this is not independent or blinded evaluation.

The first plan executed **3,230 primary queries per reader**: 630 cohort cases plus 1,800 BB field questions and 800 BB controls. The correction executed **42 follow-ups per reader**. Thus the record contains 6,460 first primary queries and 84 dependent follow-ups, not 6,544 independent samples. Native worker discovery/inspection and citation checks are not additional samples. All first and follow-up reader/scorer commands completed without execution errors.

Cryptid used the original fail-closed Bubblewrap adapter with public case inputs, pinned native files and two original worker modules. Keys, generators, scorers and Git credentials were not staged in those workers. BB retains its trusted-native-host evaluator regime; its native query API receives the ledger, question and profile. Cryptid isolation does not qualify BB as OS-isolated. This run used one Linux/Python 3.12.14 host; earlier runtime/browser qualifications remain separate.

## First result and retained fixture defect

The first Cryptid score was 268/280 in each reader. Bunyip scored 208/306 archived and 206/306 modern, with 90 positive-miss flags each. BB matched 1,800/1,800 values, 1,800 eligible citation readbacks and 800/800 controls in each reader. Wampus remained semantically unscored.

A posthoc preparation audit found a **case-sensitive literal-substitution defect in this assistant's test generator**. For example, a question referred to `the orchard memorandum`, while sentence-initial source text still said `The estuary memorandum`. Expected complete support was therefore not established by a coherent question/source fixture. Some apparent denial successes were also confounded by an unintended entity mismatch.

Affected per reader:

| Family | Affected executions | Expected complete | Expected withhold |
|---|---:|---:|---:|
| Yeti | 6 | 2 | 4 |
| Bunyip | 36 | 18 | 18 |
| Total | 42 | 20 | 22 |

The original public inputs, keys, raw runs and first scores were not edited. The [audit](repair01/PREPARATION_DEFECT_AUDIT.json) identifies all residual literals, independently of whether a case happened to pass. The correction consistently replaces sentence-initial and other case variants in sources and witnesses. Questions, profiles, budgets and expected decisions remain unchanged; years are not shifted again. Two regression checks cover the actual binding/idempotence failure class. A further source/question/witness consistency audit checked 312 expected-supported/partial cases in the corrected assembly without finding residual inconsistencies; this is a syntactic audit, not independent semantic adjudication.

Only the affected 42 cases were rerun. Corrected-only results were 6/6 Yeti and 28/36 Bunyip in each reader. Eight Bunyip wording misses remained even after their source fixtures were made consistent. Any resulting grade increase comes from corrected test construction with the same native reader bytes.

## Corrected assembly and original grades

The assembly below uses **588 unaffected first cohort outputs plus 42 corrected follow-ups per reader**. All BB results are reused from their unchanged first run. It is an explicitly composed evidence set, not a claim that the entire suite was rerun after correction. Original score files remain alongside it in the evidence ZIP.

| Cryptid family | Cases per reader | Archived matches | Modern matches | Remaining scorer misses, each |
|---|---:|---:|---:|---:|
| Chupacabra | 24 | 24 | 24 | 0 |
| Sasquatch | 44 | 44 | 44 | 0 |
| Kraken | 32 | 30 | 30 | 2 |
| Thunderbird | 16 | 16 | 16 | 0 |
| Nessie | 24 | 22 | 22 | 2 |
| Yeti | 60 | 54 | 54 | 6 |
| Jackalope | 48 | 48 | 48 | 0 |
| Mothman | 32 | 32 | 32 | 0 |
| Total | 280 | 270 | 270 | 10 |

These ten misses represent five template cases in two layouts. Kraken includes an expected partial-evidence outcome; not every miss is a missed full answer. No false-support flags were recorded by the frozen Cryptid scorers on this assembled set. Thunderbird's eight per-reader budget stops are expected outcomes under fixed caps, not eight execution failures. All 280 paired archived/modern normalized contracts match; equality is distinct from correctness.

The raw Wampus lane adds 44 lexical/layout executions per reader from 22 public historical cases (11 question strings). All 44 paired contracts match. Its original semantic keys remain unavailable, so no 44/44 correctness grade is assigned.

## Bunyip wording limits and key disagreements

Bunyip's corrected assembly retains 306 executions per reader and 120 question strings. The original 102 template records already include two source renderings. Each is crossed with the base question and two composed source-only framings.

| Question form | Cases each | Archived frozen-key matches | Modern frozen-key matches | Positive-miss flags, each |
|---|---:|---:|---:|---:|
| Base | 102 | 94 | 92 | 4 |
| `According to this source, …` | 102 | 82 | 82 | 16 |
| `Using only the supplied record, …` | 102 | 42 | 42 | 60 |
| Total | 306 | 218 | 216 | 80 |

This directly exposes wording coverage limits. Adding an apparently equivalent source-only prefix often leaves an expected-supported question unanswered. The lower positive coverage is retained, not described as successful refusal. Both pins have the same 80 positive-miss flags in the corrected assembly.

The frozen scorer also records eight archived and ten modern false-support flags. Their interpretation is separately audited without changing any grade:

- **Eight in each reader are positive classification answers with a `Yes.` prefix.** For example, source `Birch Meadow is a community garden.` produces `Yes. Birch Meadow is a community garden.` The old literal-claim matcher rejects the extra prefix. This explains those exact-text flags; it does not silently convert the frozen scores to passes.
- **Two modern cases violate a frozen withhold expectation for a conditional opening-time field.** The answer still says `Opening time: 09:15 only if approved`. The condition is retained, but the older key requires withholding the bare opening-time question. That unresolved policy/contract disagreement remains failed under the frozen key.

The posthoc interpretation, raw hashes and unchanged grades are in `summary/POSTHOC_FLAG_INTERPRETATION.json` in the evidence packet. The 306 paired comparisons have 296 exact normalized contracts and ten changes. Two are the conditional-field outcome changes; the other eight retain their outcome/claim count but differ in report/diagnostic contract. No unmeasured safety or accuracy conclusion is inferred from that count.

## Bunyip BB: field, citation and lifecycle controls

One hundred new synthetic records (`REC-0201`–`REC-0300`) use three fields and six known question forms, yielding 1,800 questions per reader. The fixed seed is 20261227; values and IDs differ from the earlier 50-record package. This is parametric synthetic coverage, not independently sampled real-world data.

Both readers achieved:

- 1,800/1,800 supported exact field/value matches; zero incorrect supported values or execution errors.
- 1,800/1,800 accepted-question citation readbacks with exact canonical character spans and fresh native eligibility checks.
- 800/800 control expectations matched, with zero full supported answers on the controls and zero execution errors.

Each of these eight control classes has 100 cases per reader: nonexistent record, missing field, external-profile ineligibility, unproved identity, withdrawn source, corrupt source, competing owners and an additional unproved verification obligation. The result kinds are 700 abstentions and 100 conflicts per reader. The conflicts retain competing evidence; "withheld full support" does not mean no output was produced.

All source fixture files remained unchanged during reading. Character spans are canonical body coordinates, separate from raw HTML bytes and source hashes. These checks establish source-support boundaries for these queries. They do not establish real-world truth, action permission, complete mediation over other APIs or host/hardware tamper protection.

## What expanded and what remains open

The round adds parameter/layout coverage for eight Cryptid families, Bunyip source-only wording contrasts, raw Wampus continuation, and BB's additional lifecycle/whole-question controls. Native rules did not change. The completed recovery result, first expansion result, preparation defect, correction freeze, follow-up and assembled interpretation retain separate identities.

This continuing Al assistant recovered earlier artifacts, extended them under Mitchell's direction and executed the new plan. Context, retained records and human direction were available together. No causal context-versus-records or Cast-versus-ordinary comparison was performed. New raw worker processes are software executions, not independent AI reviewers.

Remaining limits include the missed positive/partial structures, wording-prefix coverage, the strict literal-match issue, conditional-field policy, missing Wampus keys, one-host portability and independent use. No old held/retired payload, private chat, user ledger or screenshot is released. No engine repair, merge, release or deployment is part of this result.

The next reviewer should verify [the evidence packet](../../handoff/cryptid-expansion-01.zip), inspect both attempts and correction lineage, and assess the bounded conclusions with adverse findings intact. A successful transport readback or CI run is not a successor's substantive review.
