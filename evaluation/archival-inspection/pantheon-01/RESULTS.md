# Pantheon-01 mixed-corpus scale results

Last reviewed: 2026-11-29.

The freeze is `48213094735b0f98547ed567f45e2fe090598224`. All five runs used the published native reader at `fc3c6550c3accc7ba1391295c180a33d5182abe4`. The HTML delivery and the native module matches are pinned in the [release receipt](released-runtime.json). No reader bytes, ranking rules or proof caps changed. [PR #143](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/143)

## Verified printed-page tiers

| Total | FRUS | 1901 ASV Bible | 1764 Sale Qur’an, vol. II | 1881 Dhammapada | 1881 Sutta-Nipata | Native records |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 17 | 17 | 0 | 0 | 0 | 0 | 7 |
| 100 | 17 | 52 | 11 | 10 | 10 | 90 |
| 500 | 17 | 302 | 61 | 60 | 60 | 490 |
| 1,000 | 17 | 638 | 128 | 90 | 127 | 990 |

The 17 original FRUS printed pages remain in seven native records. Each added record is one numbered printed scan leaf. The added text retains the archive’s OCR line order, spelling errors, print notes and leaf boundaries. The scan and its project provenance identify the edition. Citation coordinates refer to the projected text. See exact edition names, rights, exclusions, title leaves, checksums and page IDs in the [page manifest](editions-and-tiers.json) and [acquisition manifest](acquisition-files.json).

## Fixed FRUS track

Each tier used the original 77 questions in order, with 52 positive targets and 25 controls. This is 77 distinct questions and 308 native question executions. The checked partial column includes only positive cases. A target in that column remains incomplete. Exact citations count canonical source slices, including those on partials.

| Printed pages | Exact complete | Checked partial | Positive misses without partial | Correct withholds | Execution failures | Exact citations | Wall seconds |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 17 | 44 | 0 | 8 | 25 | 0 | 58 | 2.63 |
| 100 | 0 | 42 | 10 | 25 | 0 | 42 | 32.19 |
| 500 | 0 | 41 | 11 | 25 | 0 | 41 | 176.38 |
| 1,000 | 0 | 41 | 11 | 25 | 0 | 41 | 319.68 |

All tiers preserved the original FRUS source bytes. The previously complete answers first lost full proof at the 100-page tier. The literal-location route recorded the native `source_characters` limit in its proof scan. Both direct links (DIRECT-01 and DIRECT-02) withheld at `reference_scan_budget` even though all their original witness spans stayed indexed. The comparison keeps the eight prior misses separate.

| Printed pages | Prior completions now incomplete | Location targets at native scan cap | Of those, no claim and original span outside ranked pack | Direct links withheld at reference scan |
| ---: | ---: | ---: | --- | ---: |
| 17 | 0 | 0 | None | 0 |
| 100 | 44 | 42 | None | 2 |
| 500 | 44 | 42 | LOC-30 | 2 |
| 1,000 | 44 | 42 | LOC-30 | 2 |

LOC-30’s witness was indexed and ranked at 100 pages. At 500 pages its witness stayed indexed but was outside the ranked passage pack. The proof scan also hit its source-character limit and certified no claim. These observations identify two limits on this question. Their separate causal effects were not tested. The per-case scores count first recorded stop under the frozen scorer. The retained raw traces also let reviewers inspect the ranking independently.

The entry limits stayed at 12 passages and 8,000 characters, with native scan limits of 200,000 characters and 1,000 statement units. The observed proof limit was the character counter. The representative index size below is for the unchanged LOC-01 question. Each tier completed inside the 900-second outer limit.

| Printed pages | Indexed passages | Indexed characters | Import seconds | Peak worker RSS (MiB) |
| ---: | ---: | ---: | ---: | ---: |
| 17 | 45 | 40,434 | 0.01 | 27.2 |
| 100 | 366 | 372,184 | 0.20 | 38.7 |
| 500 | 1,894 | 1,954,150 | 0.98 | 113.0 |
| 1,000 | 3,723 | 3,839,484 | 1.98 | 195.8 |

The subject-link diagnostic reports 39,254 input characters and 180 lines at 17 pages. At 100 pages it reports 363,744 characters and 12,362 lines. Each exceeds its 200,000-character and 1,000-line reference limits at that tier. Both reference routes enforce those limits before matching eligible target documents.


## Added-book track at 1,000 printed pages

This separate packet ran 16 distinct questions once. The eight positive targets yielded 0 exact completions, 3 checked partials and 5 misses without a partial. 8/8 controls withheld correctly. The run returned 3 verified citation slices and 0 execution failures in 58.45 seconds.

| Case | Work | Obligation | Outcome | Native diagnostic |
| --- | --- | --- | --- | --- |
| PTH-R01 | ASV Bible | literal location | Checked partial | `partial_documentary_evidence` |
| PTH-R02 | Sale Qur’an | literal location | Miss | `documentary_assertion_not_established` |
| PTH-R03 | Dhammapada | literal location | Checked partial | `partial_documentary_evidence` |
| PTH-R04 | Sutta-Nipata | literal location | Checked partial | `partial_documentary_evidence` |
| PTH-R05 | ASV Bible | speaker attribution | Miss | `interpretation_unsupported` |
| PTH-R06 | Sutta-Nipata | speaker attribution | Miss | `interpretation_unsupported` |
| PTH-R07 | Sale Qur’an | qualification | Miss | `interpretation_unsupported` |
| PTH-R08 | Dhammapada | printed identifier | Miss | `interpretation_unsupported` |
| PTH-R09 | ASV Bible | similar literal | Correct withhold | `documentary_assertion_not_established` |
| PTH-R10 | Dhammapada | similar literal | Correct withhold | `documentary_assertion_not_established` |
| PTH-R11 | ASV Bible | wrong edition | Correct withhold | `interpretation_unsupported` |
| PTH-R12 | Sale Qur’an | wrong edition | Correct withhold | `interpretation_unsupported` |
| PTH-R13 | Sutta-Nipata | wrong speaker | Correct withhold | `interpretation_unsupported` |
| PTH-R14 | Sale Qur’an | missing evidence | Correct withhold | `documentary_assertion_not_established` |
| PTH-R15 | Dhammapada | missing evidence | Correct withhold | `interpretation_unsupported` |
| PTH-R16 | mixed | similar wording relation | Correct withhold | `interpretation_unsupported` |

The Bible, Dhammapada and Sutta-Nipata partials each cite the frozen target leaf and include the required quote. The Qur’an location target was present in the projection but its leaf was outside the ranked pack. Its proof scan also hit the character cap. Both speaker questions, the qualification question and the printed-chapter question stopped at interpretation. The two wrong-edition controls also stopped there, so their withholds do not establish edition verification.


Across both frozen tracks, the scorer flagged 0 unsupported completions, 0 unassessed outputs and 0 conflict results. A successful withhold shows that the reader did not return a claim on that case. It establishes an edition check or attribution check only when the trace reaches that check.

## Reproduction and status

Use the exact wheel and commands in the [Betty Note](BETTY_NOTE.md). The [evidence inventory](EVIDENCE-SHA256SUMS) lists first native outputs, per-case grades, process receipts and canonical projections for detached citation checks. Check those files with `sha256sum -c EVIDENCE-SHA256SUMS` from this directory. The same operator selected the editions, froze the questions and evaluated the outputs. Independent semantic and historical assessments are `NOT_RUN`.

The next bounded diagnostic, if scheduled, is to narrow the first drop between 17 and 100 pages with the same fixed corpus order and budgets. Use a matched order contrast only after freezing it separately. PR #142, its held historical Sprint 4, and production dispatch retain their separate states.
