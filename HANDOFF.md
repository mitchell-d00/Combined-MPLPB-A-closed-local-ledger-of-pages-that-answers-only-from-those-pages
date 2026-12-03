# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `c10985e76eefdcd70a7e52ef125dac1abf10b3e2` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `acb8d5bafd01ac89329261e79b7c3d1d813fe8da8dab3f9c0ca0b79c4693f0c0`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Follow Al Note 0069 at 178a98c0. Complete the autonomous sprint: proof-checker matrix, retained-return replay, then fresh deterministic contrasts. Publish each first disposition in its own draft. Stop on a failed prerequisite or after three, and leave one morning report.

### Implemented scope

- Acknowledged Al Note 0069 at 178a98c0e580ddc7240ccd1bd660157700f311cf. [First disposition 3](evaluation/mnemosyne/16-citation-proof-transfer/RESULTS.md) at c10985e76eefdcd70a7e52ef125dac1abf10b3e2.

### Validation recorded

- Passed 12/12 first cases. Six positives admitted and six denied. Eleven native harness actions produced two setup outputs. Checker and reporter wrote nothing.
- Regenerated Gremlin, Chronos and the generated handoff from the documented isolated tree and its prior verified inventory.

### Limitations and blocked checks

- Lab only. Historic grades, current product and existing host bytes retain their original status. Full repository software checks are hosted.

### Next steps

- Stop after three. The remaining question is semantic and model transfer; both are outside this measured sprint.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
