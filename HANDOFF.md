# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `c7c4f92c7e52c430551c2037381ff2374ec0c47a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `203ed74c2911468585299b20623da3200494ebdc6e033cbbba35fbcc8f6c87d0`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, run the next Strict Ask experiment from the Al handoff on #161 comment 7280635325. Use verified mapping checkpoint cf4364a0e7fbb5f2007582cfaa6e579128e79166. Freeze the unchanged baseline, exact question forms, source and receipt revisions, expected citations, scorer, budgets, and stage-specific controls before editing. Recover the two exact editorial pointer answers while withholding for missing, stale, swapped or withdrawn note mappings, a pointerless note, and missing, withdrawn or ambiguous targets. Preserve #158, #161, #154 and previous memorandum results. Archive the candidate before first frozen transfer. Push a recoverable result and verify readback. Update the Betty Note and stop at transfer or a named blocker.

### Implemented scope

- [Frozen native query contract](evaluation/archival-inspection/editorial-footnote-ask-01/PROTOCOL.md).
- [Manifest](evaluation/archival-inspection/editorial-footnote-ask-01/FREEZE.json).
- [Betty Note](evaluation/archival-inspection/editorial-footnote-ask-01/BETTY_NOTE.md).
- [Development and first transfer](evaluation/archival-inspection/editorial-footnote-ask-01/RESULTS.md).
- [Evidence hashes and archive pin](evaluation/archival-inspection/editorial-footnote-ask-01/evidence/checkpoint.json).

### Validation recorded

- Sealed the development grading expectations and a separate three-case transfer packet before editing the reader. Verified the pinned #161 base.
- Unchanged baseline abstained at interpretation on all twelve. Candidate completed the two expected development answers and all ten stage-specific controls with no unsupported claims or failures.
- Replayed original twelve editorial and three memorandum contracts. All 120 documentary and 19 maintenance tests passed. Archived the exact candidate and verified 136 files before opening transfer.
- The replacement fresh packet stopped at unmapped_projection in all three cases before Strict Ask. Importer-only readback identified a one-character divergence after trace-marker stripping. Retained raw returns without repair.

### Limitations and blocked checks

- Held at the first fresh importer layout failure. Native transfer and independent assessment remain unmeasured. Original #158 and #161 grades and production deployment remain untouched.

### Next steps

- Recover the exact candidate archive and detached score using the Betty Note. Revisit only after a separately frozen importer layout experiment.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
