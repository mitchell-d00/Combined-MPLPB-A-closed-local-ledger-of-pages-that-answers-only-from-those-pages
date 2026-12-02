# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `bc0364ec48b4135bc3642a645a9036dfd92ea04c` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `5dfa39f5c9307d61494c76928491f4363b17f1603d57f9df3de4d4363158e246`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Read and acknowledge Al Note 0062 at bde0221e75423f16ddcf426c5b80e079ade58bd1. Execute its four authorized tests in order: gate admission, model/progress integration, restart recovery, and fresh transfer. Freeze each test and publish its first results or blocker in a separate draft PR before continuing. Preserve prior failures. Stop after four dispositions; no merge or deployment.

### Implemented scope

- Acknowledged Al Note 0062 at bde0221e75423f16ddcf426c5b80e079ade58bd1. [Test 2 first result](evaluation/mnemosyne/02-progress/RESULTS.md) at evidence commit bc0364ec48b4135bc3642a645a9036dfd92ea04c.

### Validation recorded

- Full criterion failed in both lanes. Each ready run wrote one checked audit; neither missing control wrote or completed.
- Gremlin regenerated from exact changed bytes and unchanged tracked inventory hashes. The scoped extracted lab source and score-only replay are recorded with the study.

### Limitations and blocked checks

- Lab only. The original #194–#196 grades and local ridge and continuation archives retain their original pins. The full repository archive suite is left for hosted checks.

### Next steps

- Freeze the independently authorized restart recovery test.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
