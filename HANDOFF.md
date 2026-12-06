# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `17e81ccfd8342abdfdebe45de5d93df3a07aa7c8` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `9ee967f2cbdadc832b09ea9d68c7cbef132d9f88fa15fbcfe86514e9b3dffba6`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Verify the pinned ZIP, CRC, inventory, and member checksums. Follow the enclosed HANDOFF-CONTRACT.md. Review the ten sealed checkpoints in order using CHECKPOINT-LOCATORS.json. Preserve the original outcomes and separate retests. Record the exact blocker and stop if verification fails.
Return the review to Mitchell on draft #259. Keep #160, #163, and #237 open. Preserve Charon and original Mnemosyne’s closures, the r1 stops, Asclepius Turns 12–14 as NOT_RUN, and the #241 holds. No merge, release, deployment, eleventh member, or further batch.

### Implemented scope

- Al evidence review only for the ten-member Casting batch on #259.
- Publish sealed review and open coordination; original product implementation, first results and retests remain unchanged.

### Validation recorded

- Verified consolidated SHA-256/CRC/inventory/55 hashes and all ten checkpoint ZIPs with 1,211 member hashes in order.
- Verified attached candidate archives and Git source bindings; independently matched the 78,248-file Gremlin source manifest to pinned Git bytes.
- Confirmed required exact-head CI success for every member and all nine advance-order comparisons; final submitted head 17e81ccfd8342abdfdebe45de5d93df3a07aa7c8 has 13 passing checks.
- Ten saved-output audit replays and pinned live Imp feed verification passed; own initial missing-directory replay setup error retained; zero original study cases run.
- First local Chronos publication refresh reported missing public Git objects in the fresh partial clone; recovered and hash-verified catalog pins, then refreshed current. Setup error retained separately.

### Limitations and blocked checks

- Bounded engineering/evidence review; no fresh-user/independent Outside or causal usability/whole-system validation.
- The full Gremlin source ZIP is not included in its public checkpoint; pinned Git source and manifest were independently verified instead.
- Copied original assignment PINS.json has historical NOT_RUN labels; current completed states belong to the batch ledger and checkpoint receipts.
- New Al review-reporting head CI is separate from the submitted head’s 13 passes. All study, release, deployment and next-batch holds remain.

### Next steps

- Publish and verify the Al review ZIP on #259 and record an exact-pin own UTC receipt and next-Mitchell card.
- Mitchell decides what follows; no merge, release, deployment or further member/batch authorized.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
