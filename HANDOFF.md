# Repository handoff

Last reviewed: 2026-12-13.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `878341967a86c9cc7d46718d821c7f752886c57c` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `0e33039c6d8a285e40cecb722c1ab4599c0d9f767bd77f6ac3b3aa66c65b7d6c`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

The other MPLPB repos: link them to Combined as separate tools and explain their relationships to Combined and Nabu. Add agreed task-based discovery, starting points, prerequisites and examples.

### Implemented scope

- Document eight separately maintained MPLPB repositories with task, literal function, example, prerequisites, source pin and relationship type.
- Link the chooser from README and the component map; retain independent releases, preserved parts and experiment scopes.
- Provide reciprocal README links through explicit scoped draft PRs and publish the corresponding Nabu human/JSON/JavaScript discovery.

### Validation recorded

- Inspected all eight default-branch READMEs at recorded full revisions.
- Checked the five preserved parts against parts/README.md and existing package guidance.
- No runtime changes, benchmark reruns or research-hold changes.

### Limitations and blocked checks

- Documentation relationships do not certify interoperability or transfer test results.
- Upstream repositories and the copies preserved inside Combined are separately revisioned.

### Next steps

- Check documentation, Gremlin and handoff consistency.
- Publish a scoped draft with pinned evidence and verify remote bytes.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
