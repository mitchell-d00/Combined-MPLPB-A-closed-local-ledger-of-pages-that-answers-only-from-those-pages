# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `90f624cf15dd070cbbad50430ca1fb5ca31119d2` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `781cf6e7773163b161576ee3467651f96b178fa587e9c84e84f388e17d164448`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Keep Sprint 4 separate from what Sprint 1 teaches you. Before opening the detailed #142 results, seal the source frame, fixed draw, question-family mix, and question-selection and replacement rules. Continue the diagnostic and repair work.

### Implemented scope

- [Current Betty Note](evaluation/archival-inspection/historical-reading-0020/BETTY_NOTE.md). Trace historical reading on the verified release.

### Validation recorded

- Wampus #141 held and verified separately. Al Note 0020 and diagnostic pins recorded before running.
- The source frame, fixed draw, four-family quotas and selection and replacement rules are privately sealed. No detailed #142 outputs have been opened.
- Exact release replay: Scout 0/18 and 6/6 withholds; 22 originals 4 complete, 3 partials, 3 conflicts, 12 abstentions; eight FRUS misses confirmed. Original claim reviews retained separately.
- Fact and direct-link development cases frozen separately. Targeted authentic fact follow-up sealed before runtime edits. Broader transfer design remains separate.

### Limitations and blocked checks

- Original grade and prior evidence remain pinned. Independent assessment NOT_RUN.
- Prior released failure evidence was visible. Same-operator repair follow-up stays targeted; broad transfer and independent review remain NOT_RUN.

### Next steps

- Run the two repaired routes one at a time, retaining first outputs and exact stage controls. Open the separate targeted fact packet only after pinning the candidate.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
