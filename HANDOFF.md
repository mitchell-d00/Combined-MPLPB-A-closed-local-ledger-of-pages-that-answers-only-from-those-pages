# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ceb66d96e79f275efde7c1908cf3f3bb9b699a54` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `19763039efdbae5eb559fbbf7a4558b2b56dad392e37318f76ea2cb876b35b61`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Pantheon-03. Keep both verified memorandum links working as the collection grows. Read Al Note 0025, reproduce 22 to 23, freeze the held packet, and preserve original historical scores and separate tracks.

### Implemented scope

- [Pantheon-03 Betty Note](evaluation/archival-inspection/pantheon-03/BETTY_NOTE.md).

### Validation recorded

- Pinned main, verified unchanged released reader source paths, froze corpus prefixes and boundary controls. Held packet hashed before implementation.
- Baseline reproduced both direct links at 22 and reference scan withholding at 23. Candidate exact links 12/12 across six tiers, development 30/30, non-target preservation 150/150 and separate historical 22/22 plus seam rows 22/22.

### Limitations and blocked checks

- Routing only. PR #142, literal proof, LOC-30, two-link composition, Wampus and held Sprint 4 remain separate. Production dispatch stays inactive.

### Next steps

- Archive the pinned candidate, verify private held-packet hash, run first fresh and retain its neutral aggregate.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
