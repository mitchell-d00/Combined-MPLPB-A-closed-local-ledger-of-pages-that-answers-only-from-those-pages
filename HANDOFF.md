# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `6c3896f5f13a2b4cb0b7e9d4251f52f48840f4a5` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `aeca7e93378df2906bf0f0c53b57223e7572d008a01ac9f4ff87356011fd33ab`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, append Eye sprint 06 — Ariadne’s Thread as the fourth PR in the series.

Can an Eye help a reviewer follow a documentary proof and identify the exact link that holds or breaks?

Freeze three public Ariadne-01 returns from PR #136: the successful DIRECT-02 identification, the first wrapped-name false completion, and the target-withdrawal withhold. Compare traces alone with the same traces plus an Eye report.

Score whether reviewers cite the decisive witness, locate the broken link, and state what the surviving proof establishes. On the successful control, the proof identifies the referenced memorandum. Submission, receipt, and execution remain unresolved.

Count trace reads, Eye report reads, and elapsed time. Preserve the original Ariadne results and record this comparison in its own draft PR under the same checkpoint rules as Eyes 03–05.

### Implemented scope

- [Eye sprint 06 Betty Note](evaluation/eye-sprint/06-ariadnes-thread/BETTY_NOTE.md)
- [First results](evaluation/eye-sprint/06-ariadnes-thread/RESULTS.md)

### Validation recorded

- Frozen review inputs e912dee154aac609d0f073afc6eb3f68488c80e4. Tested read-only report 6c3896f5f13a2b4cb0b7e9d4251f52f48840f4a5. Archived report and scorer reproduced.
- The navigation gate met its frozen criterion. Both arms used the same three-trace budget. Exact decisions 6/6 → 6/6. Decisive reads earlier for Eye in 4 matched reviews, earlier for traces alone in 0, and tied in 2.

### Limitations and blocked checks

- Same-operator preparation and scoring with four fresh Codex sessions. The study measures neither independent nor human review.
- Reader and production execution did not change.

### Next steps

- Review this draft with Al. The linked Betty Note records the exact scoped resume commands.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
