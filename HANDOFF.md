# Repository handoff

Last reviewed: 2026-12-11.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `f62bf6ced82dd4860018aa7c62f0fa5576d39b21` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `15e6df0f506e8c089ad39d320d27b3237cf3d6718bf744ec80ef6ae85f69401b`.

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
- Preserve first hosted Gremlin stale-map rejection and refresh the existing generated map without weakening its rule.

### Validation recorded

- Counter fixture tests pass on3.8.20 and3.12; pinned metadata and physical sums verified.
- Measured main8ac7b5:79372tracked files,3663963791bytes; evaluation76610files; core108files.
- README179lines and quickstart unchanged; infrastructure/status/docs checks pass.
- Nabu local static build18tests pass; counts visible across four cards/API/client and historical turns unchanged.
- Evidence ZIP SHA 5834d8013c35c17e7389a4c4b594dce1691797b39f11f696bc62e04f737697bd passedCRC,inventory and every member hash.
- Nabu Site version58published;6changed public entry points match committed build; archive-identity assumption failure retained separately.
- Correction packet hash 864ff5f8a0d791b3342e0479991280a8cfe592a7c1ffb74824e3c276d425e8a4 passedCRC,inventory and allmember hashes.
- Corrected local Gremlin and Chronos checks and11metadata/map controls pass; final fresh hosted CI remains separate.

### Limitations and blocked checks

- This is a pinned metadata inventory, not a live file count, benchmark or clone-size promise.
- Audience scopes overlap; other Nabu projects and Site source are outside repository totals.
- No evidence migration/deletion, history rewrite or reduction in full clone size.
- Managed Site browser QA unavailable; exact-headCI and deployed publication remain separate receipts.
- First Gremlin check remains failed at f62bf6; fresh corrected-head checks are separate.

### Next steps

- Verify public evidence bytes and required exact-head checks, then publish this documentation update.
- Publish and verify Nabu Site path/count consistency, preserving its audience.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
