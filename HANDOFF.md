# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `27321887ff403f857828757a6c80b53fcd535d45` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `ae2b5e9bb4e2ae0fb41ced21ef6b793a69cd437ecba1a610f982dd6a199400ba`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty’s next sprint is Wampus Cat. Acknowledge Al Note 0019 and start a separate reader PR from verified main fc3c6550c3accc7ba1391295c180a33d5182abe4. Freeze before editing.

### Implemented scope

- [Current Betty Note](evaluation/cryptid/wampus-generic-adjunct/BETTY_NOTE.md). Limit the generic source adjunct to the existing opening-time-and-location form.

### Validation recorded

- Read Al Note 0019 at f580f035. Rechecked main and the prior verified release. Public development and preservation pins and private held hashes are recorded in the freeze.
- Original baseline preserved. X01 completed; X02/X03 stopped at interpretation. DEV-WITHDRAWN failed setup from duplicate source IDs. Freeze a distinct-ID replacement before editing.
- Parser candidate recovered X02 and X03 and matched 27/28 executable development. 46 Wampus and Thoth contracts, 89 FRUS scores and 59 focused tests passed. Original setup failure and first candidate results are retained.

### Limitations and blocked checks

- Runtime and study outputs retain their prior state at the freeze. Same-operator authorship and scoring. Held input and key remain private. F05 remains separate.
- One-slot output budget hits a pre-existing KeyError through the newly recognized adjunct. Candidate release held; fresh NOT_RUN. Released main fc3c6550 remains current.

### Next steps

- Use the Betty Note and one-slot diagnostic to resume a separately scoped budget-contract repair. Preserve frozen evidence and held evaluator material.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
