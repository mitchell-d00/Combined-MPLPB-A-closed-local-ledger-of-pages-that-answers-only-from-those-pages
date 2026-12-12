# Repository handoff

Last reviewed: 2026-12-12.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `e777a9c039a69218239a56c9a5ccd03ade96b06e` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `39c715b4ca19791711456f26c049fd7e35ac52b331916d4c6f61fcc064b4c125`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Yes what would be good today? I was thinking an audit from pr1 to today checking loose ends
This is also not first audit from pr1 they should be in history
Name it something appropriate we will build a contract around it
I agree and check other cast for triangulations for diagnostic use
Once Themis ships give it a card and tablet on nabu

### Implemented scope

- Name Themis: Audit and Reconcile the Record; publish a proposed manual/software-assisted v0.1 contract and keep it separate from prospective qualification.
- Continue the earlier PR1–144 review, Clio PR1–216 snapshot, December5 tidy-up and December9 maintenance record; preserve all original snapshots.
- Audit all292 PR metadata records through293 and selectively reconcile publications, prior findings, current source, artifact retention, branch protections and actual cast outputs.
- Add the dated audit report, complete inventory and reproducible evidence ZIP to Clio history. No product runtime or original study changes.
- Queue a dedicated Themis Nabu card and clay tablet after actual shipping; leave the current audit and proposed contract labeled as preparation.

### Validation recorded

- 292 PRs enumerated in25-record pages with an empty final page;15 verified as an issue.189 merged,92 open,11 closed unmerged.
- All215 Clio PR numbers remain;77 newer records and six normalized prior state changes. Metadata replay reproduced from the extracted45-member ZIP; CRC/inventory/all44payload hashes passed.
- Full PR file listings for159/236/279/281/288 reconciled by main Git blobs;18 direct artifact references checked via metadata,17 listed/one not listed.
- Bear active on main with required archive-first/regression, no bypass actors; all15 PR293 jobs and current main push workflows passed.
- Clio/Chronos/Gremlin/Imp checks passed; Argus exact base/head report produced121review and55unchanged relationship observations. No independent reviewer claim.
- Public one/two/twelve-slot budget probe returned abstain/partial/supported with zero/one/two claims; no exception and no held Wampus inputs accessed.
- Daily conditional publication watch created successfully; it requires explicit verified shipping, avoids duplicate publication and stops after verified completion.

### Limitations and blocked checks

- This is complete metadata inventory plus targeted reconciliation, not an exhaustive re-execution of every historical diff/experiment or whole-system certification.
- Proposed Themis contract written after initial observations; prospective acceptance contrasts remain NOT_RUN.
- Original private/held payloads and old bulk CI ZIPs were not downloaded. Metadata presence is not artifact integrity verification.
- Current papers/notes and desktop candidates need separate integration decisions; existing holds and pair-specific approvals remain.

### Next steps

- Complete public byte readback and exact-head CI reporting for draft #294; return findings and proposed contract to Mitchell for the next decision.
- Return the prioritized follow-up list and proposed contract to Mitchell; no automatic merge, bulk PR closure, history/artefact deletion or held-study restart.
- After Themis ships, publish its independent Nabu card/tablet with actual delivery type, evidence, prerequisites and limits; verify live readback.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
