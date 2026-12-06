# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `2b337a13f1a74acd6519a5a280d90724725716f6` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `bfe3443aa78759b7d25f7ae7a0428d600408e7a966ae59689ec6661ef1da0153`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s do that

### Implemented scope

- Prepare Note 0083 / user-journeys-01: ten serial user-needs adoption/integration engineering journeys for Betty.
- Reconcile accepted cast work from #261 with exact public-description/research files and additive public_system manifest field from #262 on one unmerged preparation candidate.
- Freeze external calculator/chess source pins and captured public Nabu catalog; no journey executed.

### Validation recorded

- Exact imported file hashes and additive manifest reconciliation recorded; no native runtime source changes.
- Packet outer/member checks, extracted verifier, affected metadata/docs and scoped compatibility checks follow before publication.

### Limitations and blocked checks

- All ten journeys and independent user/Outside/BOA evaluation remain NOT_RUN.
- Required CI at the exact assignment head and both source heads must pass before Betty starts; each journey gets its own final reporting-head gate.

### Next steps

- Publish/verify Note 0083 and give Betty the exact literal assignment card.
- Betty opens one new cumulative implementation draft from that exact card commit; stops after ten or first unresolved blocker. Preserve all holds and #160/#163/#237 open. No main merge, release, deployment or further batch.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
