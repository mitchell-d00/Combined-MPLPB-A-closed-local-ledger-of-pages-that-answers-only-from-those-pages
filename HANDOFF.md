# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `990ed894e18510f8c1bbc9e3ce25daf190f8208f` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `e40f0d0fad52ec98afedc7e2eebc9e19260aa813df92eedc6191d83602efdfae`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty — Casting / casting-01 / Note 0080
Complete the single Charon pilot without intermediate M relay. Retain first failures, separate repairs/retests, and return one consolidated draft with verified evidence. Observe the packet’s stop rules and all existing holds. No merge, deployment or next member. Return the next-Al handoff card.

### Implemented scope

- Bring the Charon guide and static discovery onto main-based candidate. Keep existing callable transports and the current comfort map.
- Prefer explicit assignments, retain ambiguity, and verify one public nonblind evidence example.

### Validation recorded

- Verified Note 0080 ZIP and all eight member hashes; verified both retained source proposal heads.
- Unmodified-main route recorded 2 passes, 5 misses, and 1 unrun case. Candidate checks pending.

### Limitations and blocked checks

- Engineering walkthrough only. Independent Outside review, release, deployment, and other cast members remain out of scope.

### Next steps

- Verify and test a committed archive, retain first candidate results, and then publish and verify one draft and exact-head evidence.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
