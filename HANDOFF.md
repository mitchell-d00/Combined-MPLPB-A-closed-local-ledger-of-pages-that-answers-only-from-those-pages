# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `5970b75a39234fccdefbcb704fbfb3615c375306` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `fc7f40b6f5166418cc9d481af65ca55e316be4267dbd3f4a4c5938e380fdbea3`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Catch up through Al Note 0031. Freeze and run 0030 original-byte readback before starting the connected collection experiment.

### Implemented scope

- [Original-byte Betty Note](evaluation/archival-inspection/connected-collection/byte-readback/BETTY_NOTE.md).
- [Connected collection Betty Note](evaluation/archival-inspection/connected-collection/resume/BETTY_NOTE.md).

### Validation recorded

- Verified existing Concordance and Argus PR pins and froze original bytes, exact witness ranges and detached expected outcomes.
- First readback matched both exact original and canonical witnesses. Wrong occurrence and same-visible-text stale revision withheld, revised receipt was checked, and d157 TEI remained fragment-only.
- Pinned both passing original-byte witnesses and froze separate connected collection case inputs, stages and budgets before implementation.

### Limitations and blocked checks

- Lab only. Authentic-source transfer, #147 held and production dispatch are separate.

### Next steps

- Implement the connected lab adapter and run the frozen fresh-process resume and custody controls.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
