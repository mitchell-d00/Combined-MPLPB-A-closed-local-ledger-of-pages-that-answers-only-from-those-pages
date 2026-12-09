# Repository handoff

Last reviewed: 2026-12-09.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `6c346a2ba7c810dee391b7afc6c8707687372895` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `e4a5b566ace845a6ab8c288c5f43c33a7f0b9dd4ce7c3a8598f23505c3261a8a`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make that explicit the ledger is just a part of not the product

### Implemented scope

- State Combined MPLPB / Nabu as the modular product of tools, methods, guides, roles and evidence workflows.
- Describe Nabu as catalog and user guide; identify ledger and strict reader as components in human and machine discovery.
- Publish matching Nabu copy and prepare repository documentation for review; preserve measured results, four paths and all holds.

### Validation recorded

- Nabu build and 14 existing Python tests passed; generated and live HTML, AI index and API scope checks passed.
- Repository synchronization, documentation, status and handoff checks recorded separately after execution.

### Limitations and blocked checks

- Documentation and discovery update only: no new runtime qualification or study execution.
- Repository copy remains a draft until reviewed; Nabu version 45 publication succeeded separately.

### Next steps

- Publish and verify repository outbound evidence; return draft PR to Mitchell.
- Keep Betty wording-coverage task #276 independent; all existing holds remain.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
