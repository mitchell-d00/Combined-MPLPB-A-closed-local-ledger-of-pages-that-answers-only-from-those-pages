# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a651560618f2fdb9efb285038cc9452ebfc06301` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `8b983415adea7f6c0f3e73619aeffc6f93c54d993c4ff3ca2ff06463fd4443d1`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Close the risk that Sprint 1 results steer the held Sprint 4 transfer packet.

### Implemented scope

- Adds prospective source and question selection and exposure recording in Al Note 0021.

### Validation recorded

- Verified released main, the first historical freeze in #142, and the separate Wampus hold in #141.

### Limitations and blocked checks

- Betty's detailed exposure and held packet freeze require her readback. No transfer result is claimed.

### Next steps

- Betty acknowledges Note 0021, records exposure, and seals source and question selection or names the blocker while continuing the historical long run.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
