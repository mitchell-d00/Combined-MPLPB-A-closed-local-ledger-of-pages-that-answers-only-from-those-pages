# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ac5d4def0441ab084a1a55acf787067e996ea4af` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `5418ffc32d8083f9f190ce769d72555fab5a411a840bcf4f3525d43a59414254`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Finish Pantheon-03, then run Argus-01. Freeze chunk routing and require a newly eligible unlinked duplicate inserted after directory build to invalidate in-flight proof.

### Implemented scope

- [Argus-01 Betty Note](evaluation/archival-inspection/argus-01/BETTY_NOTE.md).

### Validation recorded

- Pantheon-03 passed all 12 exact-head checks and merged with an identical tree. Argus plan, parity cases, efficiency threshold and held commitment are frozen before implementation.
- Implemented only the lab chunk adapter. The flat runtime and existing exact verifiers remain byte-identical.

### Limitations and blocked checks

- Await deployed native package verification before lab runs. Preserve the flat route if the efficiency gate fails. Production dispatch remains inactive.

### Next steps

- Run the frozen flat and chunk first arms after live baseline verification. Report coverage controls, actual membership change and efficiency independently.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
