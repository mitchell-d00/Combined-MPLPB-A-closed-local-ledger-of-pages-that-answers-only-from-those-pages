# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a13da6d14cfa996d16e8625f649b335af4211f5a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `ba06916a0e60085d953280bbc2dd674c2f39073ad0a4062986b12810ed25aea7`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Read Al Note 0059 at 48e9f682. Outside owns the README and Nabu edits. Pin the exact versions reviewers see so those updates can continue during the experiments. Run unfamiliar-cue discovery first, then recovery cost. Push a separate draft for each spin. Preserve the freeze, first returns, hashes, and verified resume command.

### Implemented scope

- Spin 1 freezes the pinned unfamiliar-cue archive, calibration, five cues, key digest, scorer and limits.

### Validation recorded

- Read Argus-01 and the JANUS-001 proposal at their exact pins. Verified the archive gateway and the separately held evidence key before exposing reviewer cues.

### Limitations and blocked checks

- Model reviewers only. The known-link calibration is outside the score. Original dispositions and release evidence retain their pins.

### Next steps

- Run the two fresh assigned reviewer sessions using the frozen packet and preserve their first returns before scoring.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
