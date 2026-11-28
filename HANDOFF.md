# Repository handoff

Last reviewed: 2026-11-28.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `cb8ba66f816f99dc9018c1dc6e321387a030b8a7` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `dd67dc70429a4a7730a56f6865eb2e8bbddcbb73f8e9aa21e728407487f18834`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Finish runnable God-line and Cryptid tests under Al Note 0017 and publish a verified checkpoint before the first run.

### Implemented scope

- [Current Betty Note](evaluation/god-cryptid-closure/BETTY_NOTE.md) pins the continuation and reconciliation for both lines.

### Validation recorded

- Main cb8ba66f and Al Note 0017 cfecf893 verified. No experiment or effect has run.

### Limitations and blocked checks

- Private evaluator custody is separate. Production dispatch stays inactive.

### Next steps

- Run the public preflight from a clean checkout and confirm remote bytes before Bunyip F05.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
