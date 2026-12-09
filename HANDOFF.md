# Repository handoff

Last reviewed: 2026-12-09.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `9c55592cb2ef21b75f660fdaefc0a27314b230be` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `3540dd5ee5fea4ae4cf50389b88f42b40708af05207aad7757b0949da5efca6c`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Merge what’s shipped we will spin Betty in morning

### Implemented scope

- M authorized merge of reviewed wording #276 and product-scope documentation #277; no new Betty task.
- #276 merged after all 13 exact-head checks passed; integrate its unchanged native code with the explicit whole-product descriptions from #277.
- Correct current draft/shipping descriptions and retain historical pins, first failures and all study/release holds.

### Validation recorded

- #276 reviewed head eba8ed47c67543268d629ad61558edd19e050307 passed all 13 checks; merge 13361738caeeb7f440c9c77b30e2beab8359b1b9.
- #277 original head 9c55592cb2ef21b75f660fdaefc0a27314b230be passed all 13 checks; its integrated head will receive separate checks.
- Nabu version45 remains published; native code comparisons and documentation/handoff checks recorded in integration receipt.

### Limitations and blocked checks

- No new runtime feature or study; all existing holds remain.
- Original 276/277 evidence and first failures remain pinned; old CI is not transferred to the integrated head.

### Next steps

- Publish integrated #277, verify exact-head checks, merge under M authorization, and verify resulting Pages publication.
- Record a recovery checkpoint for morning; do not start Betty or a new task.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
