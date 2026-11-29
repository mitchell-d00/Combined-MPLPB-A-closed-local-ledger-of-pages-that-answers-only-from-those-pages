# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a650e2ce29c7b54015316b3f540250600c7b894a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `7401d9706c064d63986a15aad0789fa0a9b426948ca9deb0eeb628919634f6d5`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Pantheon-03. Keep both verified memorandum links working as the collection grows. Read Al Note 0025, reproduce 22 to 23, freeze the held packet, and preserve original historical scores and separate tracks.

### Implemented scope

- [Pantheon-03 Betty Note](evaluation/archival-inspection/pantheon-03/BETTY_NOTE.md).

### Validation recorded

- Pinned main, verified unchanged released reader source paths, froze corpus prefixes and boundary controls. Held packet hashed before implementation.

### Limitations and blocked checks

- Routing only. PR #142, literal proof, LOC-30, two-link composition, Wampus and held Sprint 4 remain separate. Production dispatch stays inactive.

### Next steps

- Reproduce the released boundary and run the consumed historical baseline before implementing the shared candidate index.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
