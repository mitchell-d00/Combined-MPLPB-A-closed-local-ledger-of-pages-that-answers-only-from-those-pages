# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `e9645fb020ca95aa33dc4e6ca8108e8b45f6e715` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `105ccce7c8e2c2819da2c74ed41e0df2f0a0b542a37f25b80653310d9e9d2af1`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Clear #154’s documentation gate while preserving frozen protocol bytes. Rerun the exact-head checks and verify readback before merge and deployment. Run a separate frozen authentic editorial-reference transfer test.

### Implemented scope

- [Native editorial pointer freeze](evaluation/archival-inspection/editorial-pointer-01/PROTOCOL.md).
- [Document 113 baseline trace](evaluation/archival-inspection/editorial-pointer-01/known-trace.json).
- [Bounded candidate and replay commands](evaluation/archival-inspection/editorial-pointer-01/BETTY_NOTE.md).
- [First score and custody receipt](evaluation/archival-inspection/editorial-pointer-01/RESULTS.md).
- [Release gate disposition](evaluation/archival-inspection/editorial-pointer-01/BETTY_NOTE.md).

### Validation recorded

- Verified both exact eligible witnesses at native index time. Released Strict Ask stopped at interpretation_unsupported before native proof or retrieval. Froze twelve cases, budgets, exact citation grading, and private custody before modifications.
- Released comparison withheld all twelve with interpretation_unsupported. Existing native memorandum links and absent-target control behaved as recorded. Four existing documentary link tests passed.
- Candidate returned 3/3 authentic scoped answers, 9/9 claim-free controls at the intended stage, zero unsupported claims and zero execution failures.
- The two existing links and their absent-target control matched exactly. Four existing native link tests passed on baseline and candidate. Retained private score and raw outputs verified by archive extraction.
- Identified the frozen protocol’s current-guide review-marker mismatch and the first report’s missing historical hash. Registered both as historical with their exact original SHA-256 values. Runtime and first score bytes remain on their tested pins.

### Limitations and blocked checks

- One native question family. Publisher fragment provenance and canonical answer coordinates are distinct. No independent reviewer. Production release remains at main.

### Next steps

- Verify this exact head remotely and wait for all release gates. Merge and verify Pages if they pass. Run a separate authentically sourced frozen transfer comparison against released main and the unchanged candidate runtime.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
