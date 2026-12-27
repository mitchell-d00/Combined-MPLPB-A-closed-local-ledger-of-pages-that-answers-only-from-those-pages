# Native source-question framing repair

Frozen implementation: `ba46c8dcbe7397eed976697ec535fc2f96f9ff5c`.
Baseline native reader: `38231020084305c9c4b66344fe8a159150b2b739`.
Frozen input/evidence assembly: `ee4383b11d68eaac2775238e3d92a8be50847d62` (PR #312, now merged separately).

## What changed

Three question parsers handled generic source-only introductions inconsistently. A shared, finite parsing view now recognizes one initial generic record/source introduction, including “Using only the supplied record,” and “Based only on the provided sources,”. Named speakers, conditions, extra obligations and remaining wording are preserved. The original entire question still reaches policy and the answer contract. No rule selects evaluation names, IDs, answers or corpus labels.

A second failure was a natural opening-time request falling back to a raw field quote after its typed proof path found an unresolved conditional value. The automatic rewrite now withholds for contingent opening-time values located by that existing verifier. An explicit raw field read still returns the full qualified value. Unconditional textual values such as “noon” remain supported. This is bounded recognition, not unrestricted natural-language understanding or a universal condition detector.

## Development failures retained

Before editing native code, seven independently worded test methods produced 14 failing subtests on baseline382. The first candidate passed those tests, but an added contrast found an overbroad fallback guard rejected the previously supported “Opening time: noon”. The original candidate, first replay and failed contrast remain. The final guard is narrower; eight regression methods pass, including policy, source eligibility, corruption, changed actors, conflict, negation, quoted scope, conditions, additional obligations and citation-budget contrasts.

The focused suite initially hit two missing public fixture errors in the sparse checkout. Restoring the exact tracked fixture directories gave 210/210 passing tests. After workspace recovery/merge, sparse checkout omitted those fixtures again: that repeated two-error attempt is also retained; explicitly including the directories restored 210/210. Neither setup repair changed native rules, expected grades or fixture content.

## Same frozen cases, unchanged graders

The selection is the previously published corrected assembly: 588 unaffected original cohort cases plus 42 separately corrected cases, selected under the old construction audit. No old question, source, key, expected decision, profile, budget, output or grade was rewritten. All 630 cohort queries and 2,600 BB queries ran for each candidate. Repeated candidates are dependent, not independent samples. Final replay source maps match all 108 native Python files at the implementation commit. Raw run metadata uses the descriptive label `candidate-working-tree-source-map`; the separate identity receipt supplies its exact commit binding without rewriting raw records.

| Measurement | Baseline382 | Final candidate |
| --- | ---: | ---: |
| Bunyip exact frozen-key matches | 216/306 | 274/306 |
| Bunyip missed expected-supported answers | 80 | 20 |
| Bunyip frozen false-support flags | 10 | 12 |
| Cryptid exact frozen-key matches | 270/280 | 270/280 |
| BB exact field values | 1,800/1,800 | 1,800/1,800 |
| BB exact eligible citation checks | 1,800/1,800 | 1,800/1,800 |
| BB controls | 800/800 | 800/800 |

The paired audit of all 586 scored cohort cases finds 58 new key matches and zero lost key matches. Sixty Bunyip positive misses were recovered: 56 become exact key matches; four become affirmative classification answers that remain failed by the literal matcher. Two conditional-field withholding failures also become key matches.

All 12 final flags are positive classification answers of the form “Yes.” plus the exact cited source statement. A posthoc readback audit confirms that limited description for every flag; it does not replace the frozen failed grades or establish independent semantic judgment. The baseline's two conditional-field withhold violations are no longer present in the final replay. The new flag count must not be presented as zero, nor as 12 independently established unsupported factual claims.

By wording, final Bunyip results are base94/102 (four misses, four flags), according-source90/102 (eight misses, four flags), and supplied-record90/102 (eight misses, four flags). Remaining misses include nested source introductions in attributed-report questions and unsupported explicit-field wording. These stay visible for future general-class work. The eight Cryptid families retain their 10 misses. Wampus has 44 executions and no recovered semantic key; no correctness rate is assigned.

BB controls include 100 each of competing owners, corrupt sources, external profile, extra obligation, identity, missing field, nonexistent record and withdrawn source. They are authored synthetic controls. Source support under declared rules is separate from external truth, action permission and host/hardware protection. Citation offsets are canonical body character positions, not raw-byte offsets; raw source hashes are a different identity check.

## Reproduction and coverage

Run `python -m unittest tests.test_source_question_framing -q` from the pinned source. The packet contains the committed native component kit, its extracted eight-test receipt, first/final raw replays, source maps, plans, original failure logs, posthoc pair/flag audits, unchanged prior expansion packet and shared handoff contract. Verify the packet before inspecting its results with `python evaluation/question-framing-01/VERIFY_EVIDENCE.py handoff/question-framing-01.zip`.

The retained original drivers document exact local execution paths; a full score rerun additionally requires the original authorized evaluator-key custody. Raw keys are deliberately excluded. Public inputs and saved scoring outputs remain inspectable. This is an open, known-case component repair on Linux/Python3.12.14, not a blinded evaluation, independent unseen sampling, device qualification or whole-system score. Full extracted-source/hosted CI is separate from the committed native component-kit check. No browser deployment or release is claimed by this report.
