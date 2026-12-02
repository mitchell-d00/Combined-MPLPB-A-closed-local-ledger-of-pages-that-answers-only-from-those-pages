# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `914311ef873fc6a814dce6ead484b46dc960a4d6` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `01fb4d620d057744f4a2d6661570a1ce5b5a7174bea2be11db8452ce02d0b7bd`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Start Eshu under Al Note 0058 from released Shamash #189.

### Implemented scope

- Eshu-02 · Select an exact literal witness. Separate draft evidence checkpoint from Shamash.

### Validation recorded

- Eshu-02 recovered both long positives in CLI and Chromium, kept all protected cases and completed one separately frozen transfer positive in both candidate lanes.
- First result source pin 914311ef873fc6a814dce6ead484b46dc960a4d6. See evaluation/archival-inspection/eshu-02/BETTY_NOTE.md for replay and hashes.

### Limitations and blocked checks

- Same-operator synthetic transfer. Independent evaluation is NOT_RUN. Private off-workspace recovery unverified.

### Next steps

- Run Eshu-03 with fresh matched review sessions on a separate draft.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
