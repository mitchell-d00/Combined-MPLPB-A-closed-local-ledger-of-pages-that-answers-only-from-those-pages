# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `232aab0af6b155d479fbe3303b0a4fa7ea3d76e4` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `55b41467d937d2e300b3c256e6151fd749212338098c228316421a89a09f3cc4`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Do 9B next: ordinary development without that blind-session relay. Let’s get Betty on it
Note * Keep #241 held until you want to participate in the relay.
Note * Leave #182’s failure preserved for a later focused experiment.

### Implemented scope

- Implement Note0084 portable one-source-collection backup/restore via native host and generated standalone API/UI, with original bytes, native provenance and staged validation.
- Prospective format and 24 native classes plus real separate-context browser transfer frozen before execution.
- Global chats/workspaces excluded. #241 held, #182 preserved, original Journey9 stop and Journey10 NOT_RUN unchanged.

### Validation recorded

- First extracted candidatebc2020f matched22/24. Original failures and invalid-location/scoped-archive/permission setup attempts retained; no regrade or silent workflow rerun.
- Separate candidate232aab0af passed25/25 corrected native controls; original ordinary-color-question refusal retained, known explicit-record-field positive separately tested.
- Full tracked archive verified SHA/CRC/inventory/78506 member hashes, extracted before testing and all78506 source hashes unchanged afterward.
- Actual standalone UI export, closed exporter, separate fresh browser context offline restore, exact backup/citation/refusal/reopen passed after localhost setup. File:// administrator-policy stop retained.
- 60/60 affected existing Python tests, real native HTTP routes/readback/collision, existing JavaScript API, UI script/transport and full WebAssembly checks passed.
- Separate saved-evidence verifier recomputed10 original member hashes and checked original/restored/reopened equality.

### Limitations and blocked checks

- First plan remains22/24; no ordinary-question grammar repair, unseen evaluation or independent participants.
- One source collection only; no global chats/workspaces/credentials/other collection backup. Quiescent single-operation snapshot, not external-writer or power-loss durability.
- Cloudfile:// browser setup blocked by administrator; successful actual browser run used separately recorded localhost setup then offline operations.
- Required archive-first/regression at implementation and final reporting head remain separate CI observations. No merge/release/deploy/Journey10 or held-study change.

### Next steps

- Publish exact evidence ZIP and verify remote bytes, CRC and all member hashes; finish exact reporting-head required CI observations.
- Betty returns evidence to Al/M on #267 with own UTC/Imp receipt. Preserve all holds; M decides any next work.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
