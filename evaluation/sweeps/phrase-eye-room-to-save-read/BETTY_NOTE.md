# Betty Note · Phrase Eye · Room to Save a Read

Last reviewed: 2026-12-01.

[PR #187](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/187)
is consumed for this next experiment. Its [first result](../phrase-eye-stop-at-support/RESULTS.md)
still records 7/8 and 8/8 correct judgments, 8/8 exact citation sets in
both arms, and zero trace savings. The new study is stacked on that
draft to reuse its frozen review gateway and role transport.

The [protocol](PROTOCOL.md), [case and custody commitments](freeze.json)
and [checksum inventory](FREEZE-SHA256SUMS) pin the new comparison before
access. Run the dummy two-ZIP relay before admitting any live subject
claims. The live judge receipt and reveal remain pending.

From the project root, verify the freeze and resume the assigned client
from the original Cloud environment.

```sh
sha256sum -c evaluation/sweeps/phrase-eye-room-to-save-read/FREEZE-SHA256SUMS
python "$TARTARUS_CLIENT" "$ROLE_ENDPOINT" resume
```

The judge receives exact packaging instructions in the private ZIP.
After Mitchell returns the score ZIP and separately supplied digest,
use the pinned verifier before submitting any score bytes. Preserve
private custody of the exact verified score and the readback receipt.

```sh
p=evaluation/sweeps/phrase-eye-room-to-save-read
python "$p/score_zip.py" verify --judge-zip "$JUDGE_ZIP" --judge-sha256 "$JUDGE_SHA256" \
  --input "$RETURN_ZIP" --return-sha256 "$RETURN_SHA256" --output "$PRIVATE_SCORE"
python "$TARTARUS_CLIENT" "$JUDGE_ENDPOINT" resume
```
