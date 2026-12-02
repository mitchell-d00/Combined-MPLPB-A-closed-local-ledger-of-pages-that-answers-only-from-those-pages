# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `90100e16fc8f2b47c6a039dc53db1a8d2aa15497` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `8d7c09d836a196dca0902712a0d45955a2b2faac34ff343fc73fb508c43a701c`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Read and acknowledge Al Note 0062 at bde0221e75423f16ddcf426c5b80e079ade58bd1. Execute its four authorized tests in order: gate admission, model/progress integration, restart recovery, and fresh transfer. Freeze each test and publish its first results or blocker in a separate draft PR before continuing. Preserve prior failures. Stop after four dispositions; no merge or deployment.

### Implemented scope

- Acknowledged Al Note 0062 at bde0221e75423f16ddcf426c5b80e079ade58bd1. [Test 3 first result](evaluation/mnemosyne/03-restart/RESULTS.md) at evidence commit 90100e16fc8f2b47c6a039dc53db1a8d2aa15497.

### Validation recorded

- 3/3 expected process exits and recovery transitions. Zero false completions or duplicate writes.
- Gremlin regenerated from exact changed bytes and unchanged tracked inventory hashes. The scoped extracted lab source and score-only replay are recorded with the study.

### Limitations and blocked checks

- Lab only. The original #194–#196 grades and local ridge and continuation archives retain their original pins. The full repository archive suite is left for hosted checks.

### Next steps

- Pin this recovery candidate and the unchanged progress lane before preparing a separate fresh packet.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
