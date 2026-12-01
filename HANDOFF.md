# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `b45eac789ea7db7d6f75a7f0f879030443358687` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `10481d0c3df27caa8c5c64d33035824eaf5dacdf678bc4a7d301eff891ea72d7`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

We will add that to Betties spin pr set I’ll skip merge for now I’m mor interested in testing Eyes open and the eyes spins

### Implemented scope

- [Al Note 0052](handoff/al-notes/0052-argus-deep.md) records Argus Deep as an opt-in investigation route and proposes a comparison against the existing adaptive documentary investigation.

### Validation recorded

- On the pinned main baseline, the existing expert replay verified four original papers and 31 observations. All 41 focused historical checks passed.

### Limitations and blocked checks

- The preflight measured the existing investigation path. Argus Deep implementation, comparison, and transfer are NOT_RUN.

### Next steps

- Betty adds one draft to the Eye sprint series, freezes a public reference-following packet, and runs the pilot in Note 0052. Merging is on hold.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
