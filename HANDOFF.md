# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a5f1b926dbf823ab4f03521eae3078fc27a3d025` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `3105cc6a9295a67379a82324eabdff555d8376f408af961aaaeabd19458f20be`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Add it to all notes we will call it Eye sprint
Al not all
Her current spin is initial start

### Implemented scope

- [Al Note 0050](handoff/al-notes/0050-eye-sprint.md) names the sprint and records the initial and proposed follow-up experiments.

### Validation recorded

- Reviewed the published Argus watcher, pinned study reports, and open PR records referenced in the note.

### Limitations and blocked checks

- The note records the initial run as reported in progress. The proposed Reader Eye and later seams are awaiting experiments.

### Next steps

- Review Betty’s first Release Claim Review return. Use the Reader Eye comparison in Note 0050 for a later spin.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
