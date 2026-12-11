# Repository handoff

Last reviewed: 2026-12-11.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `8ac7b5e9e2ba0efffbda977455f95b0335cb6748` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `fa3d3ed8cce97bbdcc28cd26a579ba208ce77228a6d9cf1209de34c533ab2627`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Would readme description change has documentation kept up with what mplpb nabu cast is in Fri dec11-2026. We should note repo size and what parts are what so the paths have a file count.78k+files is a hit on the repo unless we keep it clean and separated.

### Implemented scope

- Publish a pinned repository map with physical directory file/byte totals and explicit overlapping four-path scopes.
- Link scope counts from README and discovery without expanding its quickstart or changing runtime.
- Refresh product/cast descriptions and correct shipped280status; preserve historical failures and all holds.
- Align Nabu live discovery/cards with the same snapshot through a separate Sites publication.

### Validation recorded

- Counter fixture tests pass on3.8.20 and3.12; pinned metadata and physical sums verified.
- Measured main8ac7b5:79372tracked files,3663963791bytes; evaluation76610files; core108files.
- README179lines and quickstart unchanged; infrastructure/status/docs checks pass.
- Nabu local static build18tests pass; counts visible across four cards/API/client and historical turns unchanged.
- Evidence ZIP SHA 5834d8013c35c17e7389a4c4b594dce1691797b39f11f696bc62e04f737697bd passedCRC,inventory and every member hash.

### Limitations and blocked checks

- This is a pinned metadata inventory, not a live file count, benchmark or clone-size promise.
- Audience scopes overlap; other Nabu projects and Site source are outside repository totals.
- No evidence migration/deletion, history rewrite or reduction in full clone size.
- Managed Site browser QA unavailable; exact-headCI and deployed publication remain separate receipts.

### Next steps

- Verify public evidence bytes and required exact-head checks, then publish this documentation update.
- Publish and verify Nabu Site path/count consistency, preserving its audience.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
