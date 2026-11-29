# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `e970b7b1383388412d4bb3a525943d781cf59370` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `f820653413b317a93eeea1f1a26c4a7d2a799899edd73561030f84efdf3f79bf`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Have Betty scale the 17 printed FRUS pages up to 1,000 pages with the Bible and other public religious books. Call the suite Pantheon.

### Implemented scope

- Coordinates Pantheon-01 in Al Note 0023 with nested page tiers, a fixed FRUS core and separate religious-text questions.

### Validation recorded

- Verified the released main and current #142 report, FRUS source-map scope and candidate public edition references.

### Limitations and blocked checks

- Pantheon corpus acquisition and execution are assigned to Betty. The 1,000-page result is pending.

### Next steps

- Betty opens a separate Pantheon diagnostic PR, freezes sources and tests, then runs the unchanged release at each tier.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
