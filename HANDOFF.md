# Repository handoff

Last reviewed: 2026-12-28.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `5e802e974b30f9e7ed91c3d47c72cbb8c5838b83` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `e73eccfe7cdf2429d7573dd966fe3f490dee7f6721061eec4e85bbcd10b027c6`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Yes let’s do that can we ?

### Implemented scope

- Implement reusable reading-comprehension rules rather than subject/question-specific exceptions: distinguish observation reports from habitation, preserve uncertainty/attribution/negation/time, and return locations with source-bounded counts and details.
- Continuing Al performs maintainer-authorized implementation in this chat; no fresh Betty/Outside or independent participant is claimed. Native proof, current source gates and unchanged budgets remain authoritative.
- Preserve all earlier source fixtures, scores, failures and held studies. The old startup task handoff at f6a9946460ac1b2e4e0a2c90971614032c8b439c is prior state, not this work.

### Validation recorded

- 124 public cases and native baseline frozen before engine edits; baseline 36/124, first candidate 80/124, repaired/final 124/124 retained separately.
- 104 focused tests passed, including 21 new regressions and overlapping frozen-matrix replay. Two real native CLI queries returned source observations and possible habitation separately.
- First engine failures, driver import/ID errors and sparse setup gap retained beside corrections. Entire source checkout materialized before handoff/archive generation.

### Limitations and blocked checks

- Finite English clause/question families, literal Unicode subject/location names, one source-local alias or adjacent reference. Not general comprehension, translation, arbitrary coreference or independent evaluation.
- Counts distinguish statements, source documents and source-stated counts. Independent real-world event count remains unknown; sightings do not prove habitation or identity.
- Exact first failed intermediate source was not committed; its retained receipt/code hashes do not fully reproduce that intermediate. Baseline and final source pins remain separate.
- Full artifact, wheel, browser/WebAssembly, hosted CI, merge and deployment checks are pending separate receipts; the current feature is not claimed live.

### Next steps

- Freeze and verify the candidate archive; run extracted-source and repository-required checks.
- Publish one component evidence ZIP in the draft feature PR, fetch/hash-check published bytes, and return the exact pinned review prompt. Retain any adverse result.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
