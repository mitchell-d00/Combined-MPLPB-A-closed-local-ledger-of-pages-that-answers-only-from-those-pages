# Repository handoff

Last reviewed: 2026-12-09.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ab8f63c63ea304e808e84141830b3a0be2977b89` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `fd25e93318d65335fd26d34f5b83e234fb56a371ef3525bff065d12d165eff21`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run: citation-budget-contract-01 / Betty return / Al review
PR URL: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/280
ZIP URL: https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/ee8b71fc2b2da16d83bdd4a75d9dd2fff4101ae4/handoff/betty/citation-budget-contract-01/citation-budget-contract-01-evidence.zip
Full commit: ee8b71fc2b2da16d83bdd4a75d9dd2fff4101ae4
ZIP path: handoff/betty/citation-budget-contract-01/citation-budget-contract-01-evidence.zip
Expected SHA-256: f1ff39b9b6cb7d4b29944a7f62dc2739a6c2b3e262c5d840a151608466d05e50
Tested runtime: 1507be5a6d790425216eff124b77b6388c1f34f9
Starting main: c1e54cbe2593a2bb5b3cb495379a5e7a26cd623c

### Implemented scope

- Review only: verify Betty’s public ZIP/source, replay144 focused tests and public budget contracts, and inspect exact-head CI.
- Preserve failed frozen-replacements87/96 and prepare a candidate-specific inactive proposal for Mitchell’s decision. No source/gate/score/hold change.

### Validation recorded

- Outer ZIP/CRC/exact46-entry inventory and45 hashes verified; all963 source hashes verified before/after tests.
- Al144 focused tests passed onPython3.10.22;1/2/12-slot saved contracts match exactly.
- Hosted artifact hash verified;87 unchanged contracts and9 full prior-pinned diagnostic-only differences confirmed.74 mutations rejected retrospectively.
- Main replay attempt blocked by sandbox:0 executed,96 NOT_RUN; first setup error and blocked attempt retained.

### Limitations and blocked checks

- PR280 CI14/15, frozen-replacements failed. Old PR110 authorization is one-pair-only, not inherited.
- Proposal is inactive pending explicit current-pin authorization, separate prospective verification and a later merge decision.
- All existing study/custody/release holds remain.

### Next steps

- Publish this review packet, verify published bytes and return to Mitchell on draft280.
- Mitchell decides on exact proposed manifest2bc06fc3ac940b73d9417aac294de65942fbe1f8d71cf64682dc226848f13ee9; no approval assumed.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
