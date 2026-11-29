# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `d2d61f4a7e829615432810f362326635ffee00e1` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `5ede520bd76786131de010bbfbcfbcd885793fbb6263ee9c91b60ceb747991af`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Give Betty her next sprint.

### Implemented scope

- Coordinates the bounded Wampus Cat generic source wording reader sprint through Al Note 0019.

### Validation recorded

- Verified PR #140 release and deployment, open PRs and PR #139's Wampus diagnostics. Locally reproduced the three published Wampus outcomes with equivalent synthetic inputs on released source.

### Limitations and blocked checks

- Wampus implementation and frozen candidate runs belong to Betty. Bunyip F05 and the remaining FRUS cases retain their existing dispositions.

### Next steps

- Betty acknowledges note 0019, opens a separate reader PR and freezes development, controls, preservation and held fresh before editing.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
