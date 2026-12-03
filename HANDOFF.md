# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `5a0e566b8977f92a59c013f241dc54858d632ac2` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `84061a379e43504fc13e09385bd4750c6454b72c30c968f8041aa5d7c543deb2`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Follow Al Note 0069 at 178a98c0. Complete the autonomous sprint: proof-checker matrix, retained-return replay, then fresh deterministic contrasts. Publish each first disposition in its own draft. Stop on a failed prerequisite or after three, and leave one morning report.

### Implemented scope

- Acknowledged Al Note 0069 at 178a98c0e580ddc7240ccd1bd660157700f311cf. [First disposition 2](evaluation/mnemosyne/15-citation-proof-replay/RESULTS.md) at 5a0e566b8977f92a59c013f241dc54858d632ac2.

### Validation recorded

- Replay passed all six rows. The first 6/6 judgments and 4/6 citation sets reproduced without changes. Five new proof admissions and one missing-primary-receipt rejection.
- Regenerated Gremlin, Chronos and the generated handoff from the documented isolated tree and its prior verified inventory.

### Limitations and blocked checks

- Lab only. Historic grades, current product and existing host bytes retain their original status. Full repository software checks are hosted.

### Next steps

- Freeze and execute only the fresh deterministic contrast packet.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
