# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `1593f9e9287397e5e710b42f6f74d04ee7f896ae` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `f6c78d472092843e73bfb88a9ac1b78a1241235cc4479f00d1646a0912c91f12`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Note that as once we get folks

### Implemented scope

- Record the proposed random-draw reproduction study under public reconstruction. Preserve the first run and document human direction, tool assistance, and what the participant verified.

### Validation recorded

- Checked that the proposal builds on the public reconstruction subnote and preserves the distinction between Mitchell-directed runs and outside-participant runs.

### Limitations and blocked checks

- Outside-participant reproduction is proposed and awaits participants. This note records no executed trials.

### Next steps

- Once participants are available, freeze the eligible public experiment list, common prompt, and draw rule before running.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
