# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `8c570059e50af341f5c1a69ef745090fed5c303c` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `ab2e82c91874b3dfd182f9a0c69554600feb6ed7235c7f845d33fbb04428d8ef`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run one authentic-source Concordance test, then merge the verified lab work. Freeze one small archival packet. Compare three paths. Merge #149 first, then #150.

### Implemented scope

- [concordance-authentic-01 freeze and Betty Note](evaluation/archival-inspection/concordance-authentic-01/BETTY_NOTE.md).
- [First authentic score and separate safety replay](evaluation/archival-inspection/concordance-authentic-01/RESULTS.md).

### Validation recorded

- Six chosen original publisher TEI records, detached exact-span expectations, comparators and discovery acceptance frozen before the first reader execution.
- Verified six original fragments against the pinned volume; released ranking 6/6 exact witnesses and both chunk arms 3/6. Nine claim-free native withholds and no execution failures. The authentic discovery threshold was missed.
- Separate synthetic replay passed both late-insertion guards, 23 fixture grades and 82 prior FRUS parity checks.

### Limitations and blocked checks

- Same-operator development transfer with no independent review. Argus-01 held fresh sealed and NOT_RUN.
- Authentic transfer remains open. Publisher TEI fragments match original byte ranges; exact passage-to-original transformation is outside this test.

### Next steps

- Recover the saved first score and raw output with the pinned Betty Note commands. Confirm sequential #149 and #150 disposition.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
