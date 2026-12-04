# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `16ba4966e23d11d32d90194380025a2675b61691` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `8deb21d3694719723af365a759c260b194cb8dd9879f6fb83374582ba14adf94`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Each cast does a PR edit with Timestamped turn

Note the patches we do as we do them for BT

Example takes questions ansewers them pr, Betty releases key to judge pr and gives m prompt to give judge

Judge pr and Al reads results

So it’s Al Betty reader Betty key judge Al

And readers can be a bunch reader 1 reader 2 and we can do separate judges too Al and Betty are the loop

### Implemented scope

- Record the canonical Al → Betty → Reader → Betty key release → Judge → Al route, with M authority/manual relay and temporary reader/judge fan-out.
- Require a timestamped own-turn PR record and addressed next prompt from each cast within actual write/visibility scope; read-only participants return exact records for an authorized recorder.
- Add a shared versioned BT patch log, recording changes while preserving first delivery failures, prior grades, active freezes and private custody.
- Review #241’s pinned public nonblind evidence: all 75 manifest entries, independent 28-case dummy reproduction and nine exact public runtime source hashes; no live/held packet or model execution.
- Publish matching Nabu machine-readable turn/patch guidance without adding cast members or an execution service.

### Validation recorded

- #241 archive CRC, outer SHA-256, Git blob SHA-1, 75 manifest entries and exact helper hash verified.
- One independent supplied dummy suite execution passed 28/28 in a separate directory with no first error; interruption recovered one return seal and score version 3 remained unrevealed.
- All nine public runtime file hashes verified at pinned #233 source; no runtime execution.

### Limitations and blocked checks

- The missing-input-ZIP report is M-reported transport evidence, not independently reproduced here. A local dummy worker is not a cross-chat attachment transport test.
- Public PR access must match the approved stage. Read-only roles do not gain writes; private activity and held payloads remain out of public records without specific release authority.
- Current protocol patches are prospective and do not restart or regrade the frozen active attempt.

### Next steps

- Validate documentation/freshness, push the focused BT patch PR and publish the Nabu update; retain immutable source/review pins.
- Betty separately records the first delivery block and prepares a verified destination route under M’s direction. This documentation turn starts no additional live subject, judge or reveal.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
