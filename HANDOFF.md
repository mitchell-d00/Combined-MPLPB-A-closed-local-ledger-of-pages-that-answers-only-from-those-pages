# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a87aa5af450d4bdbddc8cc64ccf4b3900e282026` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `d49d1fce8b8c557c5cdfb54206df31ca7f5846d08c63c354eefcd7d1f064b637`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Read Al Note 0059 at 48e9f682. Outside owns the README and Nabu edits. Pin the exact versions reviewers see so those updates can continue during the experiments. Run unfamiliar-cue discovery first, then recovery cost. Push a separate draft for each spin. Preserve the freeze, first returns, hashes, and verified resume command.

### Implemented scope

- Spin 1 freezes the pinned unfamiliar-cue archive, calibration, five cues, key digest, scorer and limits.

### Validation recorded

- AL59-01 scored 6/6 exact record and revision hits, 4/6 verified positive dispositions, 0 false matches and 2/4 justified control withholds over 45 lookups.
- First returns, costs, archive pin and exact resume command are retained in evaluation/archival-inspection/al59-discovery/BETTY_NOTE.md.

### Limitations and blocked checks

- Fresh model reviewers shared a read-only gateway by instruction. Human review is NOT_RUN. Live README and Nabu navigation were outside the measured archive.

### Next steps

- Freeze and run the different archival recovery packet in its own draft.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
