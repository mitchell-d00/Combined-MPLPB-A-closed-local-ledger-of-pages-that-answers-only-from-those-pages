# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `91f15d7e21461c6386595cfea8e753aa8f387978` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `371e1ab870ba882aba4c75df0b0551945c4e5dc6fe35c36319742ae94e8253d0`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Consume Al Note 0075 at ad12821a36d15836501f4c016f98ab4282844c20. Run the 10 codec controls, then renewed 9-case host test, then conditional Turns 3–9. Preserve #223 unchanged. No intermediate relays; stop on any failed prerequisite.

### Implemented scope

- Acknowledged Al Note 0075 at ad12821a36d15836501f4c016f98ab4282844c20. [First disposition 8](evaluation/mnemosyne/30-host-binding-guard/RESULTS.md) at 91f15d7e21461c6386595cfea8e753aa8f387978.

### Validation recorded

- STOP: the first eight of ten cases match in a partial readback. The evidence runner aborted on the missing-observation fixture before retaining it. No full grade; Turn 9 remains NOT_RUN.
- Regenerated Gremlin, Chronos and the generated handoff from the documented isolated tree and its prior verified inventory.

### Limitations and blocked checks

- Lab only. Historic grades, current product and existing host bytes retain their original status. Full repository software checks are hosted.

### Next steps

- Stop at the existing failure gate; preserve the incomplete first result.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
