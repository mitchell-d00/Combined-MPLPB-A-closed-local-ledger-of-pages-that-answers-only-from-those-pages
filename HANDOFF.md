# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `7e6ee5b0a0b1ac4c676ed88c741dc3cb866620b2` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c3e0a8b372613dfe6237edc20ada13d3b20bb7c111cfa5d3b196fa2d90773892`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Yes—there’s finished work worth publishing. I’d prioritize the infrastructure and documentation, while Betty continues the lab. My recommended release is #217 with refreshed status, followed by #198 and #213 on a checked combined revision. Keep #218–#223 and Betty’s successor experiments at their existing lab status.

### Implemented scope

- Prepare one combined TeamBuilding revision preserving #198’s five-paragraph Al direction and #213’s two-ZIP session relay verbatim on #217 infrastructure. Retain both source PR pins and regenerate coordination records instead of merging old generated inventories as authority.
- This prepared branch descends from #198 and includes the refreshed #217 source. It will be reconciled against actual main after #217 merges; exact current-main gates are required before this combined revision can merge.

### Validation recorded

- Source additions were read at #198 7e6ee5b0a0b1ac4c676ed88c741dc3cb866620b2 and #213 2381189974654ba90df32ae69a47c362e0866e66. Both inserted blocks are byte-identical to those originals, including citations and custody/reveal requirements.
- No reader, proof kernel, host adapter or frozen lab artifact is changed by the combined documentation content. Current-head regression/archive/browser evidence remains required.

### Limitations and blocked checks

- Local preparation is not main integration or deployment. #217 must integrate first, then this branch must contain actual current main and pass its own exact-head gates.
- No new model call, blind relay, lab candidate promotion or publication of held material. The two-ZIP description is a public method, not authorization of a new evaluation.

### Next steps

- Regenerate and locally check combined documentation/maps/handoff; commit the prepared merge without force-pushing or discarding either parent.
- After #217 merges, reconcile against actual main, run exact-head checks on the combined #198 revision, merge only when gates pass, and close #213 as content-integrated with exact source pins.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
