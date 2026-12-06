# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `7d7be91d6c1628125eab5f88545d2596cd02150f` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `d7b3c5d63c9886969b995035a1f80f1f942cd9104f1ff0cd886e2c31d2807019`.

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

- Verified Note 0080 ZIP inventory, CRC and eight member hashes; both source proposal revisions match.
- Unmodified main route: 2 matches, 5 misses, 1 case unrun. First scoped archive: 8 route passes; one Python fixture omission retained.
- Separate verified retest archive: 8 route passes, 30 Python passes, JavaScript API, UI and browser transport checks passed.
- Retained the delivery audit’s stale HANDOFF.md review marker and passed the catalog correction without modifying the tested route.

### Limitations and blocked checks

- Local archive tests are scoped. Full-source hosted validation is recorded on its exact head.
- No independent Outside result, merge, release, deployment, next member, or held-study work.

### Next steps

- Publish and verify one consolidated draft and evidence ZIP. Record the exact-head checks and open Imp turn.
- Return the pinned next-Al card; M decides what follows after review.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
