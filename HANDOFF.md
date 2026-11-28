# Repository handoff

Last reviewed: 2026-11-28.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `cfecf89392f8b99a897a02e4802b4ab8d151c3dd` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `69e9dbffb885fba12dfba22e4b3c1185f72924cb1d8b8ed400be3853d7b1dbe7`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run one narrow FRUS literal-location repair first and keep Wampus Cat and named F05 attribution separate.

### Implemented scope

- Coordinates one proposal-only native reader change under Al Note 0018.

### Validation recorded

- Reviewed main, PR #138's paired trace, verified #139 closure, and the maintained literal proposal and verifier paths.

### Limitations and blocked checks

- The repair, test outcomes and deployment verification are assigned to Betty. The 15 original normal misses and original grades retain their evidence.

### Next steps

- Betty acknowledges note 0018, opens a separate reader PR and freezes development, controls, preservation and separate held fresh before any edit.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
