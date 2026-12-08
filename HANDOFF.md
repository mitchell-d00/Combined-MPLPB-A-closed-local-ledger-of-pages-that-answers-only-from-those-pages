# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `e6c9ab9d1813741a819e48c877549ffe3c8d5d44` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `17136316887d5df7b0612188e5e31230477f4b64484514defcb397a8392e9436`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s get her going then give me prompt and update Al notes

### Implemented scope

- Publish Note 0087 and a checksum-sealed bounded-followups-01 assignment for Betty from merged main e6c9ab9d1813741a819e48c877549ffe3c8d5d44.
- Update Al Notes index and append an open Al assignment post; include fourteen product entry-point source pins, starter, return format and shared handoff contract.
- Record assignment scope only; no feature implementation, test execution or hold changes.

### Validation recorded

- Pinned current product source bytes and reviewed factual chat/native policy/final proof interfaces; new feature execution and qualification remain NOT_RUN.
- Documentation inventory audit, repository infrastructure synchronization and git diff whitespace check passed for assignment-only source.
- Assignment ZIP CRC, exact inventory and all five member checksums verified; all fourteen pinned entry-point files match the product base.

### Limitations and blocked checks

- This is a development assignment, not a feature result, Betty acknowledgement, running-session observation or independent user study.
- Post-merge #273 Pages status is a separate hosted observation; preserve all research/release holds.

### Next steps

- Betty verifies the exact published assignment and source pins, freezes prospective policy/baseline/fresh batch, then implements and measures only bounded follow-ups.
- Publish first outcomes and separate corrections in one implementation draft; return exact evidence and CI to Al. No merge, release or deployment.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
