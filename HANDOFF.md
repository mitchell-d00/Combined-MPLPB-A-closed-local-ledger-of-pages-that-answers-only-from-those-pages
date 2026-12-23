# Repository handoff

Last reviewed: 2026-12-23.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `b375ddd9470aac0872e2e1de527bc39040ca31a9` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `820d8e7b254e1b83b6b19e07568c46e984da2ba65900cc3886db8780a6a08320`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

It’s doing it again

### Implemented scope

- Correct the demonstrated localStorage/IndexedDB startup dependency; interface quota is advisory with explicit conversation-index/settings limits, while native restore and durable-save gates remain required.
- Preserve native Python reader, ownership, provenance, ledger saves and one-writer semantics. Preserve first results and failures. Supplied private screenshots/device settings are not published.
- OneOwner is a separate product update, using a reviewed immutable canonical engine pin and its own warning/qualification.

### Validation recorded

- Real localStorage quota exhaustion on both public baseline apps blocked before worker creation while a separate IndexedDB write/reopen/read succeeded in isolated Chromium profiles.
- Six Chromium candidate controls passed: interface denial/quota/real quota, native ledger denial/quota, and combined quota. A native collection and chat transcript survived reload by explicit IDs when interface storage failed; automatic UI-index resume is not claimed. Marker, writer exclusion and Retry recovery passed.
- Node transport, desktop UI-script, JavaScript API and current-status snapshot checks passed. First negative assertion timing failure and sparse asset/fixture setup gaps are retained separately.
- Source/evidence ZIP was verified locally with member hashes. Exact-head hosted archive checks and WebKit qualification remain pending; no release claim is made.
- The first OneOwner UI check could not click Chat because its narrow-screen Menu was collapsed. Native startup and the interface warning had already appeared. The test now opens the visible Menu before selecting Chat; the first FAIL report is retained. This follow-up changes the test driver, not native runtime behavior.

### Limitations and blocked checks

- The exact device/OS cause of the interface quota remains unresolved; this corrects a demonstrated preflight coupling and misleading classification. It does not establish universal iPad compatibility.
- Settings/conversation indexes and product Hub storage may remain unavailable when localStorage fails. A persistent warning and native chat export preserve the distinction; no volatile native ledger fallback is added.
- Sparse local map/handoff generation reuses baseline hashes only for unchanged omitted files. Full-checkout and ZIP CI must independently qualify the source.

### Next steps

- Verify the published packet and corrected source pin; run supported hosted WebKit and all required archive/native checks.
- Qualify OneOwner separately against the immutable corrected engine, then merge only green candidates and verify both public deployments.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
