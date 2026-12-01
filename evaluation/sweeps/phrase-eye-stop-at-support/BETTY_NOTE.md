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


## Judge checkpoint

The published freeze at `d9c13fff28e514bbc86b19e85816c844278cfb5e` predates the
real reviewer claims. The [dummy preflight](DUMMY-PREFLIGHT.json) used
separate fresh subject and judge sessions in the same Cloud environment.
Both independently verified their assigned archives, submitted directly
and recovered the same seal from a new client. The default sandbox
denied the first socket bind. Using the command tool's approved local
network access resolved it before any real claim.

Four separate fresh reviewer sessions submitted **16 first returns** to
Tartarus, and each verified its persisted receipt. The [judge handoff](JUDGE-HANDOFF.json)
binds the neutral first returns and offered archive. The packet contains
the frozen deck, rubric, key, neutral first returns and score template.
Mode assignments and read logs remain in runner custody. No new arm
scores or navigation outcomes are available before the locked score and
Mitchell's reveal direction.

Resume the judge from the private instructions in `START-HERE.md`.
Use the same role endpoint and supplied ZIP digest. After a submission,
run the following command in the same Cloud environment to read back the
receipt with a fresh client.

```sh
python "$TARTARUS_CLIENT" "$TARTARUS_JUDGE_ENDPOINT" resume
```

Judge score, premature stops, extra citations and paired navigation
outcomes are pending. Release decisions remain outside this turn.


## Locked score and repeatable handoff

Mitchell authorized relay of the preserved judge-authored score from the
original Cloud environment. The separate judge workspace could verify and
grade the capsule. Its client and live socket were unavailable. The
original store was reachable at version 2. Betty verified the exact score
digest, run ID, judge ID and all 32 Boolean grade fields, then used the
original judge endpoint. The [score seal](SCORE-SEAL.json) was recovered
unchanged from a fresh client at version 3. The judge authored the grades.
Betty relayed the file under Mitchell's authorization.

The [Tartarus blind-review runbook](../../../docs/TARTARUS_BLIND_REVIEW.md)
maps the full sequence for Al, Betty, reviewers and judges. The mode mapping
and read logs remain in runner custody. The first score is locked. Reveal,
arm metrics, and any release action await Mitchell's separate direction.


## Authorized reveal and first result

Mitchell explicitly authorized the mapping reveal for PR #187. Tartarus
advanced to version 4 and the receipt read back against the original
store. The unchanged judge file and metered logs reproduce the
[result and neutral mode mapping](RESULT.json).

**Gate missed.** Traces alone earned 7/8 judgments and the inline arm
earned 8/8. Both earned 8/8 exact citation sets, used 12 reads, and had
zero premature stops or extra citations. The decisive read tied in all
eight matches, with both arms at the minimum witness count. The frozen
rule required 8/8 judgments in both arms and fewer inline reads.

[Results and resume](RESULTS.md) · [Version 4 reveal receipt](REVEAL-RECEIPT.json).
The old #186 outcomes and the version 3 score seal remain at their pins.
This evidence draft is ready for Al's review.

## End-of-day handoff for Al and Betty

Mitchell called the relay **Blind Tartarus · Two-ZIP Method** and paused
work for the day. The next relay uses one blind ZIP to the judge and one
score ZIP back to Betty. The runbook distinguishes this packaging from
the verified #187 relay, which returned the exact score as a standalone
file. [Two-ZIP method](../../../docs/TARTARUS_BLIND_REVIEW.md#two-zip-method)

PR #187 stays draft at the revealed checkpoint. The first result is the
missed frozen gate recorded above. Direct judge submission across Cloud
workspaces is still open. Resume here if Mitchell brings another idea.
