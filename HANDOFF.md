# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `895b2f4c0e71491b9ab64aa97527bdee019f56af` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `bd3bdb90fe439fb83e3e29fa8737a22ed343f3d7212986dbaa564f9ff2f57b2c`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Trace the native reading gap on Document 113 to Document 114. Freeze independent wording and withholding controls before editing. Verify one bounded editorial pointer and an eligible target. Keep ranking, budgets and the first #153 results fixed.

### Implemented scope

- [Native editorial pointer freeze](evaluation/archival-inspection/editorial-pointer-01/PROTOCOL.md).
- [Document 113 baseline trace](evaluation/archival-inspection/editorial-pointer-01/known-trace.json).

### Validation recorded

- Verified both exact eligible witnesses at native index time. Released Strict Ask stopped at interpretation_unsupported before native proof or retrieval. Froze twelve cases, budgets, exact citation grading, and private custody before modifications.

### Limitations and blocked checks

- One native question family. Publisher fragment provenance and canonical answer coordinates are distinct. No independent reviewer. Production release remains at main.

### Next steps

- Run the frozen released comparison, then implement and measure the narrowly scoped proof.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
