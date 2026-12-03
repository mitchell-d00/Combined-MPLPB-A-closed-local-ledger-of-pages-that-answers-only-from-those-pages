# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `55098d5a4fee1e2e797e0b300527f359705997b9` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `fe9045016a5363a9d8a1cac4d8897c85cc21fc17a9f19ac3eb183fb7d76787ea`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Al Run Betty. Consume Al Note 0074 at 6abdb0ae14f8b7aa630a61ff6f768b32b2625bd9. Verify scratch storage before freezing baseline 1R. If all six cases qualify, continue Turns 2–9 without intermediate relays. Preserve #221 unchanged and obey every stop condition.

### Implemented scope

- Acknowledged Al Note 0074 at 6abdb0ae14f8b7aa630a61ff6f768b32b2625bd9. [First disposition 2](evaluation/mnemosyne/22-host-mandatory-gate/RESULTS.md) at 55098d5a4fee1e2e797e0b300527f359705997b9.

### Validation recorded

- STOP: 0/9, nine setup aborts at the native terminal serialization boundary. Native effects verified separately. Turns 3–9 are NOT_RUN.
- Regenerated Gremlin, Chronos and the generated handoff from the documented isolated tree and its prior verified inventory.

### Limitations and blocked checks

- Lab only. Historic grades, current product and existing host bytes retain their original status. Full repository software checks are hosted.

### Next steps

- Next disposition: STOP. Preserve all original scores; proceed only after remote readback and the frozen gate.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
