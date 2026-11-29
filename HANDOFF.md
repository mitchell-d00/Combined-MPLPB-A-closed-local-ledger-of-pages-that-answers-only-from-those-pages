# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `3c17fcb4a7141d7a340da8483eeacd93eceb5362` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `a829ab6b230f2d87abe63e64f376d8289690293db5198737ad34dbfce9e2b27b`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

I’ll let her finish and we will start her cooking she just finished as I typed this

### Implemented scope

- Al Note 0036 records the #156 development and fresh dispositions and sets a separate exact-footnote experiment.

### Validation recorded

- Verified shipped main 824d28ce, Betty’s #156 report at 084a12d6, and the current FRUS projector, source units and editorial verifier.

### Limitations and blocked checks

- The selected-note experiment is proposed. #156 retains its first fresh recognition misses and stays draft.

### Next steps

- Betty freezes one authentic two-note comparison and traces the projection, note selection and native proof before any bounded change.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
