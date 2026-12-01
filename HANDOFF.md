# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `515d9fa0fae706d1e0939d74c6a0053e6af3e10a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `462fe7a38aa95f54de19d9f4930fe469c330935416fcee25e1c5d8baaa49d825`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make that explicit survival evolution information

### Implemented scope

- [Survival and evolution of information](handoff/al-notes/README.md#subnote--survival-and-evolution-of-information) in the Al goals.

### Validation recorded

- Checked the three route descriptions against the pinned released README and the statement of goals against the current Al Notes.

### Limitations and blocked checks

- The subnote states the research goal and its evidence boundaries.

### Next steps

- Use the subnote when explaining how released behavior, bounded experiments, and the public evidence record support continued review.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
