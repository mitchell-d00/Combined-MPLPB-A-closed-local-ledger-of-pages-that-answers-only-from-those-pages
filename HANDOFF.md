# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `cf4364a0e7fbb5f2007582cfaa6e579128e79166` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `60a7d420db78a4ee1261879186d877d524b5ac96fabd8357ea6f49a321b2d7a5`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, run the next Strict Ask experiment from the Al handoff on #161 comment 7280635325. Use verified mapping checkpoint cf4364a0e7fbb5f2007582cfaa6e579128e79166. Freeze the unchanged baseline, exact question forms, source and receipt revisions, expected citations, scorer, budgets, and stage-specific controls before editing. Recover the two exact editorial pointer answers while withholding for missing, stale, swapped or withdrawn note mappings, a pointerless note, and missing, withdrawn or ambiguous targets. Preserve #158, #161, #154 and previous memorandum results. Archive the candidate before first frozen transfer. Push a recoverable result and verify readback. Update the Betty Note and stop at transfer or a named blocker.

### Implemented scope

- [Frozen native query contract](evaluation/archival-inspection/editorial-footnote-ask-01/PROTOCOL.md).
- [Manifest](evaluation/archival-inspection/editorial-footnote-ask-01/FREEZE.json).
- [Betty Note](evaluation/archival-inspection/editorial-footnote-ask-01/BETTY_NOTE.md).

### Validation recorded

- Sealed the development grading expectations and a separate three-case transfer packet before editing the reader. Verified the pinned #161 base.

### Limitations and blocked checks

- Same-operator study. Frozen reader and ranking unchanged at this checkpoint. No dispatch or release change.

### Next steps

- Run the unchanged native baseline. Implement one bounded receipt-consuming proof route. Open transfer only after development, preservation and archive readback pass.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
