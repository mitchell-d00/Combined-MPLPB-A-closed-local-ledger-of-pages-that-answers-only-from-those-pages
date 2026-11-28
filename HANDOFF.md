# Repository handoff

Last reviewed: 2026-11-28.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `381b72245a298eaaad8d62824faa8b3a29092edf` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `fe56e888d4d2c03a68c88e3356f9ced2f29815a37c9e1653db5293a619b3a7aa`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Freeze and verify FRUS literal-location proposal repair under Al Note 0018. Preserve ranking, budgets, proof and original grades.

### Implemented scope

- [Current Betty Note](evaluation/archival-inspection/frus-literal-01/BETTY_NOTE.md) for the separate FRUS reader sprint.

### Validation recorded

- Live HTML and all 100 native modules matched verified main 381b7224. Original and synthetic operands, scorer and held hashes are frozen before runtime edits.

### Limitations and blocked checks

- Fresh and keys are private. Wampus generic adjunct is the next separate Cryptid repair. Preserve F05 named attribution and independent NOT_RUN labels.

### Next steps

- Run python evaluation/archival-inspection/frus-literal-01/preflight.py from clean checkout and replay unchanged baseline before implementing the narrow fallback.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
