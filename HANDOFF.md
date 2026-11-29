# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `fc3c6550c3accc7ba1391295c180a33d5182abe4` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `7fdf7da31993182a09fb30e03a38ae620e96b5ce6cdca06f3a81fc096749c60a`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Finish and checkpoint Wampus #141 under its existing freeze. Then pick up Al Note 0020 and continue in the same session.

### Implemented scope

- [Current Betty Note](evaluation/archival-inspection/historical-reading-0020/BETTY_NOTE.md). Trace historical reading on the verified release.

### Validation recorded

- Wampus #141 held and verified separately. Al Note 0020 and diagnostic pins recorded before running.

### Limitations and blocked checks

- Original grade and prior evidence remain pinned. Independent assessment NOT_RUN.

### Next steps

- Replay Scout and the 22 originals on fc3c6550, then review changed claims and the eight retained FRUS misses.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
