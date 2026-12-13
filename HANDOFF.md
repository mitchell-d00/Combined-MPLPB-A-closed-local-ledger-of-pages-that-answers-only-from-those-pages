# Repository handoff

Last reviewed: 2026-12-13.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `edef85e2d7976161e338aafec4b1b12dd5452dc4` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `14b5d542370f698fb5c7fedc7d9f1bd1c4f5bbf4cb8577a06bae4a0692038db8`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

If it’s ready to ship let’s  push and merge

### Implemented scope

- Ship reviewed Themis PR295 through normal exact-head gates and verify actual main; preserve original proposals and all first failures.
- Reconcile README PR296 with merged main; lead with plain explanations, literal functions and optional mnemonic names, with Nabu first and Enki optional research.
- Publish Themis current operating guide and additive discovery; retain compact-install versus archive boundaries and existing stable IDs/anchors.
- Complete the requested Nabu card and matching clay tablet only after shipping; preserve the original image, prompt, source hashes and human/machine consistency.

### Validation recorded

- PR295 merged at6bc22645e5f51a187b450b55aa0e98dbe3e21c2c after all16 exact-head checks. Public main tree equals qualified head and correction archive hash matches.
- Al verified75 ZIP members/74 hashes, original33/33 bytes, new13/13, seven extracted methods, nine provided replays and eight fresh controls.
- Nabu sourcefe2d24c7d42fd67f93edfa6f67471edac94b1434 published as version60, deploymentappgdep_6b1ea23157408191a6d50ff8be317138. Card/API/home/cast/path/tablet bytes match public readback.
- Nabu20 existing tests and79/79 artwork coverage pass; eighteen prior cast identities and old artwork preserved, Themis added. Browser layout QA remains unverified.
- The conditional publication watch was paused after completion. No runtime implementation changes in the README/publication integration beyond reviewed PR295.

### Limitations and blocked checks

- Read-only typed/manual-assisted audit tools; independent certification, autonomous operation and source authority remain unestablished.
- Frozen proposal, original33/33 and historical snapshots remain unchanged. Revised legacy30/33 and new13-case results have separate scopes.
- No held study, private-custody operation, bulk closure or history deletion performed.

### Next steps

- Regenerate and verify documentation/current-status/maps/handoff, publish the integrated PR296 head and observe fresh exact-head CI.
- Merge PR296 through normal gates, verify final main and record complete shipping/publication receipts.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
