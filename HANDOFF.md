# Repository handoff

Last reviewed: 2026-12-12.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ecb5f181f6acf4ae41287fa6dc6fce72241bc6c4` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `9b4fb1ef6150151a84b734fd293b60193d2cdb4de679222607389b097ea7a748`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Nice it finishes push and merge

### Implemented scope

- Name Themis: Audit and Reconcile the Record; publish a proposed manual/software-assisted v0.1 contract and keep it separate from prospective qualification.
- Continue the earlier PR1–144 review, Clio PR1–216 snapshot, December5 tidy-up and December9 maintenance record; preserve all original snapshots.
- Audit all292 PR metadata records through293 and selectively reconcile publications, prior findings, current source, artifact retention, branch protections and actual cast outputs.
- Add the dated audit report, complete inventory and reproducible evidence ZIP to Clio history. No product runtime or original study changes.
- Queue a dedicated Themis Nabu card and clay tablet after actual shipping; leave the current audit and proposed contract labeled as preparation.
- Merge approved capability documentation #293, reconcile audit/history #294 onto that exact main and merge only after fresh required exact-head checks pass.

### Validation recorded

- 292 PRs enumerated in25-record pages with an empty final page;15 verified as an issue.189 merged,92 open,11 closed unmerged.
- All215 Clio PR numbers remain;77 newer records and six normalized prior state changes. Metadata replay reproduced from the extracted45-member ZIP; CRC/inventory/all44payload hashes passed.
- Full PR file listings for159/236/279/281/288 reconciled by main Git blobs;18 direct artifact references checked via metadata,17 listed/one not listed.
- Bear active on main with required archive-first/regression, no bypass actors; all15 PR293 jobs and current main push workflows passed.
- Clio/Chronos/Gremlin/Imp checks passed; Argus exact base/head report produced121review and55unchanged relationship observations. No independent reviewer claim.
- Public one/two/twelve-slot budget probe returned abstain/partial/supported with zero/one/two claims; no exception and no held Wampus inputs accessed.
- Daily conditional publication watch created successfully; it requires explicit verified shipping, avoids duplicate publication and stops after verified completion.
- PR293 merged at3a79f3e55605171d72817b50aac45919e77ee99d after all12 exact-head workflows passed. Reconciled shared documentation inventory reasons; preserved both published evidence ZIPs and all historical audit snapshots.

### Limitations and blocked checks

- This is complete metadata inventory plus targeted reconciliation, not an exhaustive re-execution of every historical diff/experiment or whole-system certification.
- Proposed Themis contract written after initial observations; prospective acceptance contrasts remain NOT_RUN.
- Original private/held payloads and old bulk CI ZIPs were not downloaded. Metadata presence is not artifact integrity verification.
- Current papers/notes and desktop candidates need separate integration decisions; existing holds and pair-specific approvals remain.

### Next steps

- Regenerate and check maps/handoff, publish the integrated #294 head, verify published archives and observe fresh exact-head CI before normal protected merge.
- Verify both finished document sets on public main and record final merge receipts.
- Themis Nabu card/tablet stays queued for an explicit verified shipping record for its delivered scope; proposed contract acceptance remains NOT_RUN.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
