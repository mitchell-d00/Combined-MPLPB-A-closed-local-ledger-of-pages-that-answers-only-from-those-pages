# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `bdee30d3a7161c44535727128dbeed6ccb1153ec` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `6875e3fc4cdcb4a35abf75a9a97f8f01de81714968971d85a8473473f72d20c7`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Read Al Note 0059 at 48e9f682. Outside owns the README and Nabu edits. Pin the exact versions reviewers see so those updates can continue during the experiments. Run unfamiliar-cue discovery first, then recovery cost. Push a separate draft for each spin. Preserve the freeze, first returns, hashes, and verified resume command.

### Implemented scope

- Spin 2 freezes a different archival-scale recovery packet, matched locator success and controlled miss views, and a shared authorized fall-back.

### Validation recorded

- AL59-02 recovered all eight exact records. Complete frozen context was 3/4 working and 2/4 controlled miss. Across two complete matched pairs, recovery added two attempts, 2,472.5 payload bytes and 4.35 seconds on average.
- First returns, costs, archive pin and exact resume command are retained in evaluation/archival-inspection/al59-recovery/BETTY_NOTE.md.

### Limitations and blocked checks

- Model-only reviewers in a shared Cloud workspace. Two Eshu pairs could not enter the comparable-cost estimate under the frozen field matcher. Human active work was not measured. README and Nabu edits belong to Outside.

### Next steps

- Both spins are closed on their first measurements. Review the separate draft records and retain the original scoring limits.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
