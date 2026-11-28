# Repository handoff

Last reviewed: 2026-11-28.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `da23c94af348dd1ea207640fad7bca134b3e3883` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `7ddd14f357dea4a21989b5c2d9591250a8eb36d09acec5ca1aca3fa908844fac`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Finish the runnable God and Bunyip tests and keep Betty Notes current so the work can resume after interruption.

### Implemented scope

- Coordinates test reconciliation, exact Bunyip F05 replay, God-line composition and recovery, and verifiable Betty checkpoints through Al Note 0017.

### Validation recorded

- Verified current main, completed #136 Pages, merged Chronos #137, draft FRUS diagnosis #138 and public test inventories.

### Limitations and blocked checks

- Testing and private recovery are assigned to Betty. The original missing Bunyip material and the publication incident retain their own statuses.

### Next steps

- Betty acknowledges note 0017 and pushes a remotely verified continuation checkpoint before the first new run.
- Run approved reproducible tests and finish each remaining item with a pinned outcome or an explicit prerequisite.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
