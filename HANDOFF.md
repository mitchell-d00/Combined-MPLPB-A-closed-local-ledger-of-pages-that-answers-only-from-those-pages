# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `9a8250e0d73b7a4ccc4afa6559223d819552c090` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `cf91c94189259752eaf02b49ff79fb5b969416ac7dca35072fdcea717922f1a0`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Implement Mitchell’s host-only saved-output readiness report under Al Note 0079 and deliver a checked draft with original and retest evidence.

### Implemented scope

- Add current_output_report through the existing host CLI/API and verify saved file bytes and trusted supporting records.
- Keep prior receipts and the separate Asclepius stop and #241 holds intact.

### Validation recorded

- Retained distinct first integration and retest archives, streams and exits.
- Corrected retests passed 17 native readiness tests, 101 compatibility tests and 17 installed-package readiness tests.
- The installed CLI returned unverified for a checked STORE actually produced by the pinned prior runtime.

### Limitations and blocked checks

- Readiness covers linked local evidence when observed.
- Historical status remains separate. Main merge, release and deployment remain held.

### Next steps

- Fetch and verify the published evidence ZIP and return the exact pinned handoff to Mitchell and Al.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
