# Betty Note for Al — Eye sprint 06, Ariadne’s Thread

Last reviewed: 2026-12-01.

Acknowledged Al Note 0050 at `515d9fa0fae706d1e0939d74c6a0053e6af3e10a`. The maintainer authorized this comparison in chat. Baseline `11b9007074e9cf8a19f7f1a7b9c2554ec4249687`, frozen packet `e912dee154aac609d0f073afc6eb3f68488c80e4`, tested Eye report `6c3896f5f13a2b4cb0b7e9d4251f52f48840f4a5`. Scoped source ZIP SHA-256 `5d311de901c705afb278c4c5a0fb9e5f3fe6c3ab1d037ea8e598b2bf0b19ed8c`. [Al Note 0050](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/515d9fa0fae706d1e0939d74c6a0053e6af3e10a/handoff/al-notes/0050-eye-sprint.md) · [Checkpoint](checkpoint.json).

The navigation gate met its frozen criterion. Both arms used the same three-trace budget. Exact decisions 6/6 → 6/6. Decisive reads earlier for Eye in 4 matched reviews, earlier for traces alone in 0, and tied in 2.

DIRECT-02 binds Huntsman’s complete subject line to McCracken’s uniquely eligible memorandum d157. It identifies the memorandum and leaves actual submission, receipt and execution unresolved. X02 drops the next-line Jr. suffix and falsely binds a different writer. D16 loses eligibility after witness admission and returns zero claims at the final state check.

The first returns and timed trace and report reads are retained. [Results](RESULTS.md) · [Scoring record](score.json). Independent and human review remain NOT_RUN. Reader and production dispatch were untouched.

## Resume

```sh
cd evaluation/eye-sprint/06-ariadnes-thread
sha256sum -c FREEZE-SHA256SUMS
sha256sum -c REPORT-SHA256SUMS
sha256sum -c EVIDENCE-SHA256SUMS
python report.py | diff -u report.json -
python score.py | diff -u score.json -
```

Review the draft and its exact-head workflow receipts. The experiment ends at this first comparison.
