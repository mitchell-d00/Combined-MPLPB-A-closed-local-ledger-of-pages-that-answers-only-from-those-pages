# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `e7c3f8b14de2e842543fb0ac749b501084664c37` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `5da496d232d20e4fd496aa5085ae36dbbb08c4d570632ce0d83eddc9a0fb4b19`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Also I’d go with Shamash for using MPLPB and Enki for developing it. Both come from the same Mesopotamian tradition as Nabu.

### Implemented scope

- Name the README routes Shamash — Read the Ledger, Enki — Build the Ledger, and Nabu — Explore the Record.

### Validation recorded

- Checked all three names and their destinations in the intended order.

### Limitations and blocked checks

- The README names identify entry routes to the existing product guide, lab guide, and public index.

### Next steps

- Use the named routes to read, develop, or observe the work.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
