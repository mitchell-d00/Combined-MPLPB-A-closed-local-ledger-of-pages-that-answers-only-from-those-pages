# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ff2a0f1c337d1cd1d856a958e1992b3c5022a9f7` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `5f6ba4f25e582d0dc857f08eca60c5bf52c393ad99dba1169f437170ba4734f5`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Al, add Janus as a register of possible development paths.

### Implemented scope

- Al Note 0039 scopes JANUS-001 as an optional staged-review experiment distinct from the Argus release comparison.

### Validation recorded

- Checked the pinned Argus report and its frozen functional and efficiency dispositions.

### Limitations and blocked checks

- The path is proposed and confers no authority. Argus’s original held fresh packet remains sealed and NOT_RUN.

### Next steps

- If Mitchell selects JANUS-001, Betty freezes a separate public staged-review task before implementation.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
