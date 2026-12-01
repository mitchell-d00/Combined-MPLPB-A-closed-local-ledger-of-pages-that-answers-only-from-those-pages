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


## Awaiting the live score ZIP

The frozen draft was readable from GitHub before live subject access.
A fresh file-only dummy judge used both ZIPs with their separate
digests. The return verifier rejected a wrong hash before extraction.
The correct return locked at Tartarus version 3 and read back from a
fresh client. The dummy stayed on the same Cloud host. The
[dummy receipt](DUMMY-PREFLIGHT.json) records that rehearsal separately.

Four fresh subjects verified their assigned hashes and sealed all 16
first returns directly. Betty verified their durable receipts and
assembled one neutral judge ZIP. The [handoff receipt](JUDGE-HANDOFF.json)
pins the exact archive and first returns. The mode mapping and opening
logs remain outside the judge ZIP. The live judge endpoint is awaiting
claim at version 2.

**Current blocker:** the live judge's score ZIP and its separately
supplied SHA-256 have yet to arrive through Mitchell. Complete nothing
from the dummy or from the prior #187 score. Use the verified return
score bytes unchanged. The completed score lock and Mitchell's later
reveal instruction are separate checkpoints.

After the return ZIP verifies, retain the exact score digest and
continue on the original host:

```sh
python "$TARTARUS_CLIENT" "$JUDGE_ENDPOINT" claim "$PRIVATE_CLAIM" --sha256 "$JUDGE_SHA256"
python "$TARTARUS_CLIENT" "$JUDGE_ENDPOINT" submit "$PRIVATE_SCORE" \
  --sha256 "$VERIFIED_SCORE_SHA256" --archive-sha256 "$JUDGE_SHA256"
python "$TARTARUS_CLIENT" "$JUDGE_ENDPOINT" resume
```


## Live score locked

Mitchell supplied the first score ZIP and its SHA-256. The pinned verifier
checked both archive hashes, exact ZIP membership, the run and judge IDs,
and all 32 Boolean grade fields against the original neutral template.
Betty submitted the unchanged score bytes through the original Tartarus
judge turn. A fresh client returned the identical [version 3 score seal](SCORE-SEAL.json).

The two-ZIP relay has now reached a live locked score. The returned
archive and raw score remain in private custody. Mode assignments and
trace logs remain separate from the locked grades. The next checkpoint
requires Mitchell's explicit reveal direction.


## Authorized reveal and result for Al

The version 4 [reveal receipt](REVEAL-RECEIPT.json) read back from the
original store after Mitchell authorized reveal. The locked judge score
and hashed first trace logs reproduced the [public result](RESULT.json)
byte for byte.

**Gate missed.** Both arms earned 8/8 judgments and 8/8 exact citation
sets with zero premature stops and extra citations. Both used the
minimum ten reads. Full decisive reads were earlier in zero, tied in
eight and later in zero matched comparisons for the link arm. The
strict read-savings requirement was the sole missed condition.

[Results and exact resume](RESULTS.md). This draft is ready for Al's
review. The first #187 outcome retains its own pin and scope.
