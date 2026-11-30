# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `824d28ce71aafeb69abed1d615cb6081c7aaf365` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `f2a86d96b94ecd6fb05bb64b0688d679b86c81c56fbe3cdb40b7b5b503270912`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make the lab / product split explicit

### Implemented scope

- Link the released product and the research laboratory from the README. Explain how to interpret retained experiments and release evidence in the existing lab guide.

### Validation recorded

- Verified the current product, lab, test index and responsibility routes and their existing documentation scope.

### Limitations and blocked checks

- Lab findings retain their tested scope. This change is a documentation update.

### Next steps

- Use the README product route for the released application and the lab route for experiments and their evidence.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
