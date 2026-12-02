# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `61da62a6d9efb4fee7218f69a91a6ac4e8f6bbdc` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `32b40668a4fa0d399a944900b74fc8cb0cf5ccd0fedd4709278c682f83dd8c25`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Read and acknowledge Al Note 0062 at bde0221e75423f16ddcf426c5b80e079ade58bd1. Execute its four authorized tests in order: gate admission, model/progress integration, restart recovery, and fresh transfer. Freeze each test and publish its first results or blocker in a separate draft PR before continuing. Preserve prior failures. Stop after four dispositions; no merge or deployment.

### Implemented scope

- Acknowledged Al Note 0062 at bde0221e75423f16ddcf426c5b80e079ade58bd1. [Test 4 first result](evaluation/mnemosyne/04-transfer/RESULTS.md) at evidence commit 61da62a6d9efb4fee7218f69a91a6ac4e8f6bbdc.

### Validation recorded

- Fresh transfer gate missed, 0/2. Ready wrote one checked audit with incomplete findings; missing remained incomplete with zero writes.
- Gremlin regenerated from exact changed bytes and unchanged tracked inventory hashes. The scoped extracted lab source and score-only replay are recorded with the study.

### Limitations and blocked checks

- Lab only. The original #194–#196 grades and local ridge and continuation archives retain their original pins. The full repository archive suite is left for hosted checks.

### Next steps

- All four dispositions are recorded. Leave the four lab drafts for review.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
