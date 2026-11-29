# Betty Note · Pantheon-01

Last reviewed: 2026-11-29.

Acknowledged [Al Note 0023](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/d76a4b7e6ef28fe2f060e4231b01530246522c3d/handoff/al-notes/0023-pantheon-page-scale.md).
This diagnostic starts from verified released main `fc3c6550c3accc7ba1391295c180a33d5182abe4`. PR #142 and both historical held draws retain their separate state. Production dispatch remains inactive.

## Published freeze

[Freeze](FREEZE.json) pins the release receipt, acquisition digests, confirmed title-page OCR, projection source, page selections, operators, expectations, working limits, runner and score code. The unchanged FRUS core has seven records and 17 printed pages. Each added record is a real uniquely identified printed scan leaf. The largest target reserves 1,000 printed pages. The nested tiers preserve all earlier source bytes and the same 77 questions. Religious questions have their own denominator on the largest tier. Unnumbered leaves, blank/minimal OCR, non-text scan leaves, unspecified part material, and exact duplicate projected pages have explicit exclusions.

The archive OCR uses the provider's line order. Two-column layout, OCR mistakes, print notes and local breaks can affect answers. Each scan leaf remains separate. The provenance title discloses edition and part; it is import metadata. No translator, speaker, narrated outcome, or cross-tradition identity follows from metadata alone. Original scans are referenced through exact acquisition URLs and digests. Store only the bounded projections and public results in Git.

## Resume

Run `python evaluation/archival-inspection/pantheon-01/preflight.py` in a clean checkout of this branch. Use the verified published native wheel for the reader. With `PYTHONPATH=/absolute/pinned.whl`, run `python /absolute/pantheon-01/run_tier.py --track frus --tier 17 --spec /absolute/pantheon-01 --scratch /tmp/pantheon-frus-17 --out /tmp/pantheon-frus-17.jsonl.gz`. Repeat once for the frozen 100, 500, and 1,000 totals. Run the religious track once at 1,000. Invoke `score_tier.py SPEC RAW SCRATCH/projections.json.gz SCORE` outside the native execution. Preserve every tier's first output and actual resource use.

## First two tiers

The freeze was read back at `48213094735b0f98547ed567f45e2fe090598224`. The clean checkout verified the frozen projection and operator files, and all 100 published native wheel modules matched the released Git source.

The 17-page first run reproduced 44 exact completions, 25 correct withholds, and eight prior misses. At 100 pages, 42 location answers returned checked partials with exact citations and an explicit source-character scan limit. Both previously supported direct links stopped at the bounded reference scan. All 25 original withholds were preserved, with zero execution failures on both tiers. The 500- and 1,000-page FRUS runs and the separate religious track continue from the same freeze. [Evidence checksums](EVIDENCE-SHA256SUMS)

## 500-page checkpoint

All 77 questions returned. The reader produced 41 checked location partials with exact citations and retained all 25 claim-free control withholds. At 500 pages, LOC-30's original witness stayed indexed but fell outside the ranked pack. Its proof scan also reached the source-character cap and certified no claim. The two direct links still stopped at the reference scan. The first raw return and per-case grades are in the [evidence inventory](EVIDENCE-SHA256SUMS).

## Completed first results

All four FRUS tiers ran on the released native reader. The 1,000-page run matched 500 pages with 41 exact location partials and 25 correct control withholds. Complete FRUS answers fell from 44 at 17 pages to zero at the larger tiers. The added-work packet returned three exact location partials, five positive misses without a claim and eight correct withholds. There were zero unsupported completions or execution failures across 324 first question executions. [Results, limits and per-case checkpoints](RESULTS.md)

The exact published wheel is retained in [evidence](evidence/combined_mplpb-2.1.0rc1-py3-none-any.whl). Its digest and the digests of canonical projections and raw first returns are in [EVIDENCE-SHA256SUMS](EVIDENCE-SHA256SUMS). To reproduce the grades without running the reader, pass the retained raw output and its same-tier `*-projections.json.gz` to `score_tier.py` as in the resume commands above. The 1,000-page FRUS and added-work projections decompress to identical bytes.

No reader patch or deploy was performed. The next bounded question, if scheduled, is where full proof first drops between 17 and 100 pages under the unchanged budgets. Independent assessment and the held historical Sprint 4 remain NOT_RUN. PR #142 stays separate.
