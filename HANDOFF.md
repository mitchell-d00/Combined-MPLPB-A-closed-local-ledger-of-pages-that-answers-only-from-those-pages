# Repository handoff

Last reviewed: 2026-11-28.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a2bed83d1b84040b766206fcddab0b45de62ba92` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c34129680bde461cd39146fb597a0a24d488f2cdb669e5ccdd901cc3ff94a7b7`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Freeze and verify FRUS literal-location proposal repair under Al Note 0018. Preserve ranking, budgets, proof and original grades.

### Implemented scope

- [Current Betty Note](evaluation/archival-inspection/frus-literal-01/BETTY_NOTE.md) for the separate FRUS reader sprint.

### Validation recorded

- Live HTML and all 100 native modules matched verified main 381b7224. Original and synthetic operands, scorer and held hashes are frozen before runtime edits.
- Frozen checkpoint and clean preflight verified. Consumed development recovered 15/15, 62/62 original contracts preserved, 2/2 withdrawal controls held, 10/10 development controls, and 126 focused tests passed. Initial sparse-fixture failure retained.
- Candidate a2bed83d archive isolated preflight 10/10 and first fresh 6/6. Keys and held text stayed outside public Git and the worker evaluator view. Local custody hash verified.

### Limitations and blocked checks

- Fresh and keys are private. Wampus generic adjunct is the next separate Cryptid repair. Preserve F05 named attribution and independent NOT_RUN labels.

### Next steps

- Verify the exact PR #140 head and public checkpoint before qualifying merge. Verify Pages and replay the published wheel. Wampus remains queued separately.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
