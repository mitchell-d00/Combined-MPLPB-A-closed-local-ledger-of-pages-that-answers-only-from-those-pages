# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `fc3c6550c3accc7ba1391295c180a33d5182abe4` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `9354a21b6c4828612f7fd79aa6ab69e6a9d3c21ed6865f8e791288e507685d9a`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty’s next sprint is Wampus Cat. Acknowledge Al Note 0019 and start a separate reader PR from verified main fc3c6550c3accc7ba1391295c180a33d5182abe4. Freeze before editing.

### Implemented scope

- [Current Betty Note](evaluation/cryptid/wampus-generic-adjunct/BETTY_NOTE.md). Limit the generic source adjunct to the existing opening-time-and-location form.

### Validation recorded

- Read Al Note 0019 at f580f035. Rechecked main and the prior verified release. Public development and preservation pins and private held hashes are recorded in the freeze.

### Limitations and blocked checks

- Runtime and study outputs retain their prior state at the freeze. Same-operator authorship and scoring. Held input and key remain private. F05 remains separate.

### Next steps

- Push and read back the freeze before editing. Establish the released baseline, implement one parser rule, run preservation and pin before first fresh.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
