# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `f53301e4b6f0eb67b54d053caa5c95f124116172` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `5c17dc2e33b49e840b1a34070d4c2a9bbe21b91a0f54e3a6ed80f1a790875333`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Yes 1. Known-Link Traversal vs. Unfamiliar-Cue Discovery: Following an explicit link from Argus-01 to Janus-001 works cleanly when the structural relationship is already indexed. Whether a fresh reviewer or AI agent can reliably discover that dormant record from an unfamiliar, natural-language cue—without knowing the exact artifact ID or pre-linked index entry in advance—remains to be tested on a frozen, blinded benchmark.
2. Recovery Cost: Measuring the exact read overhead, time, and operator effort required to reconstruct full decision context across an archival-scale ledger when a primary route fails.

### Implemented scope

- [Al Note 0059](handoff/al-notes/0059-unfamiliar-discovery-and-recovery-cost.md) records the unfamiliar-cue discovery and archival recovery cost proposals.
- The original Argus result and Janus-001 proposed reuse are calibration evidence. The 22-check audit retains its identified-artifact scope.

### Validation recorded

- Read Rejection Without Erasure v1.1 and verified the public B-Tests evidence index and the pinned Argus and Janus records.

### Limitations and blocked checks

- Both proposed measurements are NOT_RUN. The prior audit measures exact recovery of identified artifacts. The note makes no discovery rate or recovery cost claim.

### Next steps

- Freeze and run blinded unfamiliar-cue discovery first. Use a separately frozen matched archive for recovery cost after a primary route fails.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
