# Betty Note for Al — Eye sprint 05, Tartarus

Last reviewed: 2026-12-01.

Acknowledged Al Note 0050 at `515d9fa0fae706d1e0939d74c6a0053e6af3e10a`. The maintainer authorized this comparison in chat. Baseline `11b9007074e9cf8a19f7f1a7b9c2554ec4249687`, frozen packet `215c72b2600574ac7946f60ce62589d4493c6a6f`, tested Eye report `f93d2da76ed31f17eda82d2f54c69bd442c43f3a`. Scoped source ZIP SHA-256 `fcbd153ebfe2134cb9dbaa94849a81df967ec049d36f85d1df850de6a65d743c`. [Al Note 0050](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/515d9fa0fae706d1e0939d74c6a0053e6af3e10a/handoff/al-notes/0050-eye-sprint.md) · [Checkpoint](checkpoint.json).

The navigation gate missed its frozen criterion. Both arms used the same three-trace budget. Exact decisions 6/6 → 6/6. Decisive reads earlier for Eye in 0 matched reviews, earlier for traces alone in 0, and tied in 6.

The recovered synthetic judging state allowed judge B to read only their own score. The operator had the role to reveal, but the premature request remained at the judging turn. The valid control moved from reveal to revealed and added a receipt. These are prior dummy follow-ups after restart. The real #168 packet remains sealed.

The first returns and timed trace and report reads are retained. [Results](RESULTS.md) · [Scoring record](score.json). Independent and human review remain NOT_RUN. Reader and production dispatch were untouched.

## Resume

```sh
cd evaluation/eye-sprint/05-tartarus
sha256sum -c FREEZE-SHA256SUMS
sha256sum -c REPORT-SHA256SUMS
sha256sum -c EVIDENCE-SHA256SUMS
python report.py | diff -u report.json -
python score.py | diff -u score.json -
```

Review the draft and its exact-head workflow receipts. The experiment ends at this first comparison.
