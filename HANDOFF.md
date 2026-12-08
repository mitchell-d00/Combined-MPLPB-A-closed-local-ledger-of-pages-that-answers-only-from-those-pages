# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `7775a3ffca81a75f7c85fef960a0540b02d5df2a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `1d6f2c283b9b462729c6eb7bd905edcc57910c994680c21767ee2c0044d92f01`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s do that — Note0085 / conversation-rewrite-01

### Implemented scope

- Implement declared stateless source-name/field rewriting and strict factual single-collection chat routing under Note0085.
- Original-first supported/partial/source-proved conflicts preserved; native eligibility/source proof and final fresh validation unchanged in authority.
- Preserve baseline and prospective policy/fresh24; freeze candidate before first qualification.

### Validation recorded

- Assignment ZIP outer SHA/CRC/exact six-entry inventory and five member hashes verified.
- Original prototype SHA verified;11 source pins at main292e643 verified.
- No baseline or feature qualification executed; no runtime source changed.
- Baseline external oracle14/36 and10/23 reproduced; structured13/36 and9/23; fresh8/24,development5/9,chat4/7.
- Zero network calls; original source bytes unchanged.
- New runtime files compile. No candidate qualification or new test execution yet.

### Limitations and blocked checks

- Candidate not yet qualified; same-operator, not independent or blinded.
- No new implicit memory/prose/model inference, CLI verbosity, release/deploy/merge/Journey10. All holds remain.

### Next steps

- Archive committed candidate and verify exact bytes/CRC/inventory before qualification.
- Retain first outcomes and any setup error; final exact-head required CI and published readback required before acceptance.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
