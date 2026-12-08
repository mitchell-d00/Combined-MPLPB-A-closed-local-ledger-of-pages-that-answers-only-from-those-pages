# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `19f124209b07b3676ebc718639b86014fbd8afc8` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `e8085850d140d0da080762afeceaaa672ae034995660ccb56be3b7c88c2f5ce8`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s get this language experience fixed then we will merge.

Report: user-supplied outside reproduction notes and retained retest2/unit.log question.

### Implemented scope

- Publish saved Betty Note0085 final evidence after agent credit-limit interruption; Al is recorder, original Betty output and tested runtime unchanged.
- Retain all first failures/retests and explain earlier55/56 log versus final57/57.
- Prepare Al review and eventual combined integration with9B/#270, no merge before review and final combined checks.

### Validation recorded

- Al verified original ZIP CRC/exact184 entries/183 member hashes and419 runtime pins.
- Read-only saved-artifact audit passed96 query rows/79 claims/42 prepared members.
- Exact tested19f124 hosted13/13 success; original final57/57 and broader109/109 logs retained, not rerun.

### Limitations and blocked checks

- New reporting head has separate CI; public readback is subsequent.
- Al has not yet completed code review or combined integration. No merge-ready claim.
- Agent credits exhausted during packaging; saved original output recovered without rerunning cases.

### Next steps

- Publish/read back saved evidence and own Al recorder receipt, then review and integrate accepted components.
- Keep all holds, #241 and #182 unchanged; no Journey10 or unrelated release.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
