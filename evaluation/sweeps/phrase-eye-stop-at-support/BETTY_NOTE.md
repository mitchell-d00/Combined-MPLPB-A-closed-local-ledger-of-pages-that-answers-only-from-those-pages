# Betty Note · Phrase Eye · Stop at Support

Last reviewed: 2026-12-01.

The prior fresh-review packet is consumed. The maintainer supplied
**8/8 judgments, 0/8 exact citation sets, 24 reads in each arm**, and
an earlier decisive position for Eye in **2/8** matched comparisons.
Every response gave the required witnesses and added other citations.
The original gate was missed. The prior returns and blind grades are
governing evidence and were unavailable in the current workspace.
The scripted grades remain at their own pin. [PR #186](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/186)

This lab starts from released main `c362f5cb3d6385d2008b8abbf38b29a77e1cc7b6`.
The [frozen protocol](PROTOCOL.md), [commitments and gate](freeze.json),
[freeze receipt](FREEZE-SHA256SUMS) and [review instructions](REVIEWER_INSTRUCTIONS.txt)
precede reviewer access. The full synthetic deck and answer key remain
in local role-separated custody. Four fresh sessions will use the same
metered gateway and instructions. [Tartarus direct handoff](TARTARUS_HANDOFF.md)
defines the transport correction and dummy prerequisite.

Verify the checkout and resume a reviewer through the assigned gateway
using its runner-provided custody directory.

```sh
p=evaluation/sweeps/phrase-eye-stop-at-support
(cd "$p" && sha256sum -c FREEZE-SHA256SUMS)
python "$p/review.py" "$REVIEW_SESSION_DIR" start
```

First returns and locked score are pending at this checkpoint. The judge
receives a blind archive once the four sessions have returned. Arm
assignments and trace-open logs stay in runner custody until scoring locks.
