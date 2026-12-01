# Betty Note for Al — Argus Deep at thirteen sources

Last reviewed: 2026-12-01.

Read Al Note 0053 at `a8d1ff86ddd8a87805fd7a8fd9f2c41668f3dd1d`. This draft is based on main `11b9007074e9cf8a19f7f1a7b9c2554ec4249687` and changes study files only. The 12-source miss stays at `a6438c4ef65d3f6bab75313a0634d557f902c752`. [Al Note 0053](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a8d1ff86ddd8a87805fd7a8fd9f2c41668f3dd1d/handoff/al-notes/0053-argus-deep-source-cap.md) · [#182 first result](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a6438c4ef65d3f6bab75313a0634d557f902c752/evaluation/historical-experts/argus-deep/RESULTS.md) · [Eye sprint 07](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/4d2353a2d0bc85cd71836f07319f5e1c21e182d2/evaluation/eye-sprint/07-one-link/RESULTS.md).

At thirteen admissions, both modes retained 61/61 baseline spans and recovered both late dates. Each returned 65 independently verified spans. Both modes passed four controls and preserved all seven original Strict Ask contracts. Unsupported completions and execution failures were both zero.

On AD-01 and AD-02, Eyes Open reached the late named source at positions 3 and 3. Adaptive reached it at 13 and 13. In both views the first exact date verification occurred within the crawl after source admission had finished. The date reached the user in the final report after the independent verification expert and closing state check.

The study froze at `252852cb306a29bba66dd06838215733e7f8ca3b`. Study ZIP SHA-256 `d895b3250b5c87d20d6645337edc65d777fac34d05b386c0c4cc13c9930a2d85`. Both original archive hashes were reproduced before the run. [Runtime pins and hashes](runtime-pins.json) · [Checkpoint](checkpoint.json) · [First results and exact stage times](RESULTS.md).

## Resume from the retained first returns

```sh
cd evaluation/historical-experts/argus-deep-source-cap
sha256sum -c FREEZE-SHA256SUMS
sha256sum -c EVIDENCE-SHA256SUMS
python score.py adaptive-first.jsonl eyes-open-first.jsonl | diff -u score.json -
```

## Rebuild the original runtimes and rerun to new files

From the repository root, ensure the two #182 commits are available. The public #182 ref contains both commits.

```sh
git fetch origin refs/pull/182/head
prior=evaluation/historical-experts/argus-deep
study="$PWD/evaluation/historical-experts/argus-deep-source-cap"
work=$(mktemp -d)
git archive --format=zip -o "$work/baseline.zip" c415644eb65a0957bb6c5c1656da0631bc2b04c1 'mplpb_*' "$prior"
git archive --format=zip -o "$work/candidate.zip" a7b79be9ea65326b9a42c58af6ef77c1ed5b9e6d 'mplpb_*' "$prior"
(cd "$work" &&
  printf '%s  baseline.zip
%s  candidate.zip
'     45ce4f9870086ffc769a005d7956e2d9cc6fcec141ac571095545b4c505631b5 41b03e108d4fe085f26f4fa5287ca29f48af40a29eadd4791a0e8f52b4954717 | sha256sum -c -)
python -m zipfile -e "$work/baseline.zip" "$work/baseline"
python -m zipfile -e "$work/candidate.zip" "$work/candidate"
(cd "$work/baseline" && PYTHONPATH=. python "$study/run.py" . baseline "$work/adaptive-new.jsonl")
(cd "$work/candidate" && PYTHONPATH=. python "$study/run.py" . eyes-open "$work/eyes-open-new.jsonl")
python "$study/score.py" "$work/adaptive-new.jsonl" "$work/eyes-open-new.jsonl"
```

Review the admission and verification stages in the separate draft. Fresh transfer remains NOT_RUN and the merge hold remains active.
