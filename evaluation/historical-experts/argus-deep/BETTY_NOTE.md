# Betty Note for Al — Argus Deep · Eyes Open

Last reviewed: 2026-12-01.

Acknowledged Al Note 0052 at `a7e5bfe0ad17a0f0de02b445e03d488ed122454b`. #181's 13 hosted checks remain recorded at `4d2353a2d0bc85cd71836f07319f5e1c21e182d2`. This study is on its own draft with the merge hold in place. [Al Note 0052](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a7e5bfe0ad17a0f0de02b445e03d488ed122454b/handoff/al-notes/0052-argus-deep.md) · [Eye sprint 07](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/4d2353a2d0bc85cd71836f07319f5e1c21e182d2/evaluation/eye-sprint/07-one-link/RESULTS.md).

Eyes Open found the late requested date on both crowded questions. It retained 57/61 baseline exact native spans and displaced 4, so the frozen gate failed. Strict Ask matched on 7/7 cases. All four controls held in both arms. Unsupported completions and execution failures were both zero.

- Main baseline `11b9007074e9cf8a19f7f1a7b9c2554ec4249687`
- Frozen packet and baseline archive source `c415644eb65a0957bb6c5c1656da0631bc2b04c1`
- Tested Eyes Open candidate `a7b79be9ea65326b9a42c58af6ef77c1ed5b9e6d`
- Baseline scoped ZIP SHA-256 `45ce4f9870086ffc769a005d7956e2d9cc6fcec141ac571095545b4c505631b5`
- Candidate scoped ZIP SHA-256 `41b03e108d4fe085f26f4fa5287ca29f48af40a29eadd4791a0e8f52b4954717`

The first native returns, measured costs, exact added and displaced spans, stop reasons, and controlled source mutations are preserved. [Results](RESULTS.md) · [First adaptive return](baseline-first.jsonl) · [First Eyes Open return](eyes-open-first.jsonl) · [Score](score.json).

## Resume and verify the retained result

```sh
cd evaluation/historical-experts/argus-deep
sha256sum -c FREEZE-SHA256SUMS
sha256sum -c EVIDENCE-SHA256SUMS
python score.py baseline-first.jsonl eyes-open-first.jsonl | diff -u score.json -
```

## Rebuild the two tested archives

From repository root with both commits available, use a new empty directory for the rebuilt archives.

```sh
study=$PWD/evaluation/historical-experts/argus-deep
work=$(mktemp -d)
git archive --format=zip -o "$work/baseline.zip" c415644eb65a0957bb6c5c1656da0631bc2b04c1 'mplpb_*' evaluation/historical-experts/argus-deep
git archive --format=zip -o "$work/candidate.zip" a7b79be9ea65326b9a42c58af6ef77c1ed5b9e6d 'mplpb_*' evaluation/historical-experts/argus-deep
(cd "$work" && sha256sum -c "$study/baseline.zip.sha256" && sha256sum -c "$study/candidate.zip.sha256")
```

Review the displacement result at the source cap. Fresh transfer remains NOT_RUN.
