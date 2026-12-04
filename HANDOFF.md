# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ba60a7a62bbad806263c1a693536e0c4d2221dae` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `b2a7a9df3c42b9e4a3ee8fafa6e5adaf79248e81deaea75fef75aadadb41e57e`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

I agree Give Betty a small, concrete job: when the work system reports a saved output as ready, have Mnemosyne check that the required files and supporting records still match

### Implemented scope

- Al reviewed the actual native work API, CLI, execution/storage receipts and bounded artifact inspection at product/main ba60a7a62bbad806263c1a693536e0c4d2221dae.
- Prepared Note 0079 and its public checksum-bound ZIP for Betty: implement one host-only current_output_report operation through the existing native request route.
- Declared integration behaviors, historical/current status separation, trusted bindings, raw-file hashing domain, read-only reporting and compatibility limits. No runtime code or native experiment changed.
- Preserved original Mnemosyne, all Asclepius first results and the Turn 12-14 prerequisite stop; held study, merge, release and deployment remain held.

### Validation recorded

- Local assignment ZIP CRC and all four SHA-256 manifest entries verified; standalone note and shared handoff contract matched.
- Source review confirmed the actual CLI host request dispatch, native execution/input pins, checked STORE linkage and bounded local-artifact raw-file verifier.
- Before this final coordination refresh, current handoff, documentation audit, Gremlin and Chronos checks passed; all 11 agent-snapshot/handoff/documentation tests passed. Final generated metadata is regenerated and rechecked for publication.

### Limitations and blocked checks

- Assignment only: new operation NOT_IMPLEMENTED and integration checks NOT_RUN. Betty acknowledgment and execution are unobserved.
- Current readiness is bounded to checked files/records at observation time, not delivery, semantic truth, race freedom or future state.
- This metadata-only assignment has no deployed or installed-product implementation validation.

### Next steps

- Publish the validated new Al draft, verify its exact remote packet bytes and provide Mitchell the literal pinned Betty starter.
- Betty implements the scoped operation in a new draft, retains first integration results and separate fixes/retests, verifies the evidence ZIP and hands it to Mitchell and Al. Do not resume old Turns 12-14.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
