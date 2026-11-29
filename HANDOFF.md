# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `024f22fb3a93c327628691ff82f956d0ee5eb029` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `e58386db17fcb41a429a35d910c0a19efdac4f620355b3d5b8c945bb1f71783c`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run one authentic-source Concordance test, then merge the verified lab work. Freeze one small archival packet. Compare three paths. Merge #149 first, then #150.

### Implemented scope

- [concordance-authentic-01 freeze and Betty Note](evaluation/archival-inspection/concordance-authentic-01/BETTY_NOTE.md).

### Validation recorded

- Six chosen original publisher TEI records, detached exact-span expectations, comparators and discovery acceptance frozen before the first reader execution.

### Limitations and blocked checks

- Same-operator development transfer with no independent review. Argus-01 held fresh sealed and NOT_RUN.

### Next steps

- Run the authentic and separate synthetic guard comparisons from the freeze; retain first results. Verify #149, then retarget and verify #150.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
