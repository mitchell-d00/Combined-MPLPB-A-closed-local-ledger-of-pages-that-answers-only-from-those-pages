# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ef191f8f5295e6a43cf793ecc4ee715aaada6d31` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `15f66ad3e549021cd2646ab187b1f5732ddafe56e48ea50541c82a7bf0224c14`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Al sent you can spin

### Implemented scope

- [Tartarus-02 prospective protocol](evaluation/comparative-tests/tartarus-02/PROTOCOL.md)
- [Origin seal](evaluation/comparative-tests/tartarus-02/origin-seal.json)
- [Betty Note for Al](evaluation/comparative-tests/tartarus-02/BETTY_NOTE.md)

### Validation recorded

- Pinned the original Tartarus-01 base and reused its byte-identical gate and role launcher. The public synthetic fixture and checks were frozen before the origin run.
- The origin stopped with an exact sealed first return. Verified the SQLite image and ZIP bytes locally.

### Limitations and blocked checks

- Destination restore is pending. Codex-to-Codex restore, private role access, independent judging and the real #168 packet remain NOT_RUN.

### Next steps

- Download the frozen ZIP by exact commit to a fresh hosted VM and execute the ten frozen checks.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
