# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ad46646812cf5ff12739732f9e5cd5c6860f5913` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `ea9115cf25dc33e070eb50971ade5eafcf7830a67e415b6365e110843ded1d8a`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Note the draft method as preferred handoff

### Implemented scope

- Record draft PRs as Mitchell’s preferred handoff for completed nonblind work in AGENTS, TeamBuilding and machine-readable discovery.
- Betty returns one PR link, exact commit and evidence path; Al retrieves and verifies the files directly. Preserve first outputs, failures and checksums.
- New task prompts default to permitted draft publication rather than automatically requiring local-only results. Explicit local-only restrictions and blind/private custody rules still prevail.
- A draft review handoff does not authorize reruns, repairs, merging, deployment or release. No experiment or website publication is part of this preference update.

### Validation recorded

- The preferred handoff fields agree across AGENTS, TeamBuilding and public discovery metadata. Documentation audit passed for 1,523 documents and 72 result families, with historical bytes preserved.
- Gremlin/Chronos and generated handoff freshness passed. Eleven focused agent-snapshot, handoff and documentation-audit checks passed.

### Limitations and blocked checks

- No cross-chat filesystem access or automatic agent messaging was created.
- Private keys and unrevealed packets remain in approved custody. Existing study results and historical reports retain their pins.

### Next steps

- Regenerate and check repository documentation, maps and handoff, then synchronize the existing documentation PR without merging.
- Use draft-PR handoff scope in subsequent Betty assignments; retrieve completed nonblind evidence from the provided commit.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
