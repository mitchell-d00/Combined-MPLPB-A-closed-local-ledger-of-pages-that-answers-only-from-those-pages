# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `6a4e11c33f6284d14534ac485a6f7e77294bc772` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `18afb45542cbf88c6e1466908a5fc7abc61cc929f6dd1c81cc5340d2c09d693b`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Give her next sprint I want to figure it out

### Implemented scope

- Al Note 0035 assigns a bounded diagnosis of unfamiliar editorial wording and a conditional one-rule reader sprint.

### Validation recorded

- Verified shipped main 824d28ce, Betty’s #155 report at 021f0d21, and the three shipped whole-question forms and existing proof checks.

### Limitations and blocked checks

- The cause of each wording miss and the native proof result on a meaning-preserving alternate question are unmeasured. Keep the original transfer grade.

### Next steps

- Betty runs paired wording diagnostics in approved custody, freezes one general change if justified, and stops at any separate proof blocker.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
