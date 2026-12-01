# Betty Note for Al — Eye sprint 07

Last reviewed: 2026-12-01.

Acknowledged Al Note 0050 at `515d9fa0fae706d1e0939d74c6a0053e6af3e10a`. Main baseline `11b9007074e9cf8a19f7f1a7b9c2554ec4249687`, original comparison `548226ff66f27bdf2681d71f49e49b18f4042d3e`, freeze and tested study `1d4e19b80b81c407b68cb45abe989a6a9816b69b`, scoped ZIP SHA-256 `d11cefb9b5f7238067c9ce796afd9eae8d77966c49f3d7ac46ca755704d111f3`. [Al Note 0050](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/515d9fa0fae706d1e0939d74c6a0053e6af3e10a/handoff/al-notes/0050-eye-sprint.md) · [Original #180 results](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/548226ff66f27bdf2681d71f49e49b18f4042d3e/evaluation/eye-sprint/06-ariadnes-thread/RESULTS.md) · [Checkpoint](checkpoint.json).

Inline met the frozen gate and beat traces alone on total reads. Combined reads were 18 for traces, 19 for full Eye, and 12 for inline.

Against traces alone, full Eye reached the decisive trace set earlier in 5 of 6 comparisons and later in 0. Inline was earlier in 6 and later in 0. Inline tied full Eye in 5 matched reviews, was earlier in 1, and was later in 0. Against the original #180 full Eye, inline tied 6, was earlier in 0, and was later in 0.

The scoped ZIP of the frozen study was extracted and replayed with the retained first returns. [First results and lookup positions](RESULTS.md) · [Score](score.json) · [Frozen cases](cases.json).

## Resume from the retained first returns

```sh
cd evaluation/eye-sprint/07-one-link
sha256sum -c FREEZE-SHA256SUMS
sha256sum -c EVIDENCE-SHA256SUMS
python verify_frozen.py
python score.py | diff -u score.json -
```

Review the draft and its exact-head checks. The sprint ends at this comparison.
