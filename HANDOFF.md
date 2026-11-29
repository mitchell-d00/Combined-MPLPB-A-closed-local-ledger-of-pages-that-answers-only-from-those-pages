# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `7393e3a7ea6b05b96f45df79d48bfcf709234537` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `3495c2ddae8ab6c799fd7167888af773793b7f19bfb148d0f0c6570a4aabc6e8`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Pantheon-03. Keep both verified memorandum links working as the collection grows. Read Al Note 0025, reproduce 22 to 23, freeze the held packet, and preserve original historical scores and separate tracks.

### Implemented scope

- [Pantheon-03 Betty Note](evaluation/archival-inspection/pantheon-03/BETTY_NOTE.md).
- [Pantheon-03 results, application and preservation](evaluation/archival-inspection/pantheon-03/RESULTS.md).

### Validation recorded

- Pinned main, verified unchanged released reader source paths, froze corpus prefixes and boundary controls. Held packet hashed before implementation.
- Baseline reproduced both direct links at 22 and reference scan withholding at 23. Candidate exact links 12/12 across six tiers, development 30/30, non-target preservation 150/150 and separate historical 22/22 plus seam rows 22/22.
- Verified held hash after candidate pin and archive, then recorded candidate and release first fresh 6/6 each. Historical 22 native and seam rows matched. Four exact matching memo candidates at every one of the six scale tiers.

### Limitations and blocked checks

- Routing only. PR #142, literal proof, LOC-30, two-link composition, Wampus and held Sprint 4 remain separate. Production dispatch stays inactive.

### Next steps

- Verify exact-head checks, then merge a qualifying candidate and verify live deployment. Preserve other study dispositions.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
