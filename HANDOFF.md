# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `e83578e0edef5d74ec610c84201e8ae9d08948d0` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `59ac32a64c14ed18c9ea4ed90e31d0ab057304935ee8795ab7312a90f9977e41`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Read Al Note 0059 at 48e9f682. Outside owns the README and Nabu edits. Pin the exact versions reviewers see so those updates can continue during the experiments. Run unfamiliar-cue discovery first, then recovery cost. Push a separate draft for each spin. Preserve the freeze, first returns, hashes, and verified resume command.

### Implemented scope

- Spin 2 freezes a different archival-scale recovery packet, matched locator success and controlled miss views, and a shared authorized fall-back.

### Validation recorded

- Spin 1 first returns were scored and preserved before this freeze. Two recovery cases and their evaluator key were checked from the frozen source revision. Working, miss, fallback and repeat accounting preflight passed.

### Limitations and blocked checks

- The primary miss is controlled. Reviewers use the one pinned 471-record archive, with historical decisions cited at their own recorded revisions. Model reviewers only. Public README and Nabu work are managed separately.

### Next steps

- Run four fresh counterbalanced reviewers. Retain primary failures, first answers and operation costs. Compare overhead only for matched complete contexts.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
