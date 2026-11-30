# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `824d28ce71aafeb69abed1d615cb6081c7aaf365` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `6ea5375e169f501b07131d5a0b5f71580d5af86413afb994855ce4de1bdc1ad1`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Al, add Janus as a register of possible development paths.

### Implemented scope

- Add Janus with one proposed path, JANUS-001, for a separately scoped use of Argus.
- Connect the entry to the original Argus report, open work, Gremlin component links, Chronos dates and Al Note 0039.

### Validation recorded

- Verified the pinned Argus result, original sealed fresh disposition and the Al Note 0039 evidence bytes used by Chronos.
- Passed all 9 Gremlin and 12 Chronos maintenance tests, both freshness checks, the documentation audit and a direct Janus cross-navigation check.

### Limitations and blocked checks

- No staged-review workload has been frozen or run. The proposal grants no execution or release authority.

### Next steps

- If Mitchell selects the path, freeze a distinct staged-review workload and record the decision and first result through Chronos and a Betty Note.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
