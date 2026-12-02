# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `2469c04d174757575cb6d935c8f7b5487142309e` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c89e3a8d825dc2bf36c4bd53a27e17e5c3f2390d97e93b962916ee2488d38eef`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Start Eshu under Al Note 0058 from released Shamash #189.

### Implemented scope

- Eshu-01 · Find where the question stops. Separate draft evidence checkpoint from Shamash.

### Validation recorded

- Two unsplit literal witnesses missed in normal Strict Ask and CLI. Exact supplied-span verification proved both. Three controls withheld.
- First result source pin 2469c04d174757575cb6d935c8f7b5487142309e. See evaluation/archival-inspection/eshu-01/BETTY_NOTE.md for replay and hashes.

### Limitations and blocked checks

- Frozen raw-offset scorer disagreements and browser harness failures remain on record. Fresh transfer and independent evaluation are NOT_RUN.

### Next steps

- Run Eshu-02 on a separate draft with a frozen canonical citation rubric.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
