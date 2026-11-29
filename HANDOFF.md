# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `77225194b5cc2fa45cdf8d76e8ac2c3d8181c280` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `35bd17afbcd5e8a7914d5e6537f5b144cf33b1a8626c1e010a42528f6dcafa9b`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Finish Pantheon-03, then run Argus-01. Freeze chunk routing and require a newly eligible unlinked duplicate inserted after directory build to invalidate in-flight proof.

### Implemented scope

- [Argus-01 Betty Note](evaluation/archival-inspection/argus-01/BETTY_NOTE.md).
- [Argus-01 first comparison and decision](evaluation/archival-inspection/argus-01/RESULTS.md).

### Validation recorded

- Pantheon-03 passed all 12 exact-head checks and merged with an identical tree. Argus plan, parity cases, efficiency threshold and held commitment are frozen before implementation.
- Implemented only the lab chunk adapter. The flat runtime and existing exact verifiers remain byte-identical.
- Verified the Pantheon-03 deployed package and executed Argus on the exact wheel. Retained both first arms, individual mutation observations and separate build, rebuild and warm measurements.

### Limitations and blocked checks

- Await deployed native package verification before lab runs. Preserve the flat route if the efficiency gate fails. Production dispatch remains inactive.

### Next steps

- Use the frozen efficiency and functional decisions in the Argus report. Preserve the current flat release when the threshold does not qualify.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
