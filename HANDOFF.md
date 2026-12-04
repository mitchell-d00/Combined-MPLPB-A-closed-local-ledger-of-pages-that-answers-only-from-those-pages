# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `3b586fda4d84069fb6e771aa4e8f0a9f0c06792c` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `3b1f54362757c7fa63d220e0a466477820160273f27a6ec707c04201ccaf862d`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Continue Asclepius Mnemosyne protocol r2 under Note 0078 and Mitchell's #244 continuation.

### Implemented scope

- Freeze and execute Turn 11 once, then retain its first evidence on draft #246.

### Validation recorded

- Verified the committed candidate archive before executing its extracted scope.
- First disposition: PASS.

### Limitations and blocked checks

- Fixed-state synthetic reporting and clean restore only.
- Earlier results, original/r1 history and separate #241/release holds remain intact.

### Next steps

- Verify published bytes and exact-head checks before any eligible continuation.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
