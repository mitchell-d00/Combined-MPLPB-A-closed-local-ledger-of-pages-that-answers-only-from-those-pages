# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `63e13a7d5beaab9860d399a3302c68870b01965e` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `3a5ba5bc6f6099187e412ecee7c808b40c8c5224adaf1c82d029863231bf6495`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Consume Al Note 0075 at ad12821a36d15836501f4c016f98ab4282844c20. Run the 10 codec controls, then renewed 9-case host test, then conditional Turns 3–9. Preserve #223 unchanged. No intermediate relays; stop on any failed prerequisite.

### Implemented scope

- Acknowledged Al Note 0075 at ad12821a36d15836501f4c016f98ab4282844c20. [First disposition C](evaluation/mnemosyne/23-native-codec-controls/RESULTS.md) at 63e13a7d5beaab9860d399a3302c68870b01965e.

### Validation recorded

- 10/10 passed. Four authentic encodings verified and six altered, foreign or wrong-domain inputs were rejected.
- Regenerated Gremlin, Chronos and the generated handoff from the documented isolated tree and its prior verified inventory.

### Limitations and blocked checks

- Lab only. Historic grades, current product and existing host bytes retain their original status. Full repository software checks are hosted.

### Next steps

- Next disposition: 2R, subject to the published precursor gate and remote readback.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
