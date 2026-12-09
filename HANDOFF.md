# Repository handoff

Last reviewed: 2026-12-09.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `1f48daed9740e0d38e2af555b3b4061d435a5fbf` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `db8de1387532f751c3ffe301149b4cf5b1bf12a4fa20c0a225fe77d91344b9d7`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

I don’t need to rebuild it I need to make it blaring to an ai reviewer. Also remember humans read it too. And make Nabu first path and put paths after quick start. Test it as an ai coming in an ai reviewer should see full Nabu and then MPLPB as a project in Nabu. We need to make clear stuff we patch fix pin for regress etc so humans know and understand as well as machines.

### Implemented scope

- Preserve the established product description, paths, names/functions and help/FAQ; promote clear review guidance in README, AGENTS, review guide, AI index and mirrored discovery records.
- Move Nabu-first README paths after the browser quickstart and before terminal instructions.
- Make explicit the entry order: full Nabu catalog, then Combined MPLPB as one catalog project, then repository/component evidence. Publish matching Nabu copy.
- Retain first hosted infrastructure failure and synchronize JavaScript/WASM exact four-path order expectations with the requested Nabu-first review order.
- Explain the first-failure -> separate fix -> retest -> regression -> tested pin -> shipping chain in README, review guide and human/machine Nabu discovery, preserving residual limits.

### Validation recorded

- 31 existing MCP tests passed with the intentional Nabu-first review order; 14 Nabu tests and generated build passed.
- Generated entry walk verifies75-project catalog -> MPLPB record -> repository; initial live walk46 exposed missing explicit sequence, retained separately.
- Remaining local repository and publication checks are recorded after execution.
- Nabu49 published at source047bbf560bcb71ca9f38b583af37d7469eecf1e8; live catalog-first entry replay and CSS readback passed.
- Al local renders of matching published bytes passed at390/1280 after fixing dark review-link contrast and mobile-header clipping; direct Chromium TLS failure is retained, not called a live browser pass.
- First hosted infrastructure failure at1f48daed9 is preserved; local JavaScript/UI/transport retests passed after the narrow expected-order correction. Full local WASM replay remains separately observed.
- Full local WebAssembly replay passed; current handshake/native-answer retest verifies six-stage repair metadata. Nabu50 is published and public entry replay passed.

### Limitations and blocked checks

- Guidance is visible to AI clients but does not mechanically force their compliance or prescribe a favorable rating.
- This is an Al same-operator public-entry walkthrough, not a fresh independent/blind model experiment or a released held study.
- No source-answer, permission, model or pipeline feature changed.
- First hosted failure is retained at1f48daed9; corrected-head hosted CI is separate and not yet claimed as passed.

### Next steps

- Publish and verify the repository review-entry ZIP and draft PR; report exact-head CI separately.
- Return to Mitchell with live Nabu and draft repository states; preserve all holds and do not start Betty.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
