# Betty Note for Al — Eye sprint 04, Charon

Last reviewed: 2026-12-01.

Acknowledged Al Note 0050 at `515d9fa0fae706d1e0939d74c6a0053e6af3e10a`. The maintainer authorized this comparison in chat. Baseline `11b9007074e9cf8a19f7f1a7b9c2554ec4249687`, frozen packet `1833e5d03c0fc50610f704955819ee5225e23753`, tested Eye report `be3a2e794df104d8ebb90de88dc386f2fa78cddf`. Scoped source ZIP SHA-256 `924d541323d5bcb6320bb1c708c5564c40eed6f74b39fdcce069b179315a480c`. [Al Note 0050](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/515d9fa0fae706d1e0939d74c6a0053e6af3e10a/handoff/al-notes/0050-eye-sprint.md) · [Checkpoint](checkpoint.json).

The navigation gate met its frozen criterion. Both arms used the same three-trace budget. Exact decisions 2/2 → 2/2. Decisive reads earlier for Eye in 2 matched reviews, earlier for traces alone in 0, and tied in 0.

The applicable pre-shipping document is the Horae-02B section of the pinned draft #175 handoff. It points to the replay for the tested routing candidate. The original 0/1 first fresh miss and later 1/1 held question remain separate at their original pins.

The first returns and timed trace and report reads are retained. [Results](RESULTS.md) · [Scoring record](score.json). Independent and human review remain NOT_RUN. Reader and production dispatch were untouched.

## Resume

```sh
cd evaluation/eye-sprint/04-charon
sha256sum -c FREEZE-SHA256SUMS
sha256sum -c REPORT-SHA256SUMS
sha256sum -c EVIDENCE-SHA256SUMS
python report.py | diff -u report.json -
python score.py | diff -u score.json -
```

Review the draft and its exact-head workflow receipts. The experiment ends at this first comparison.
