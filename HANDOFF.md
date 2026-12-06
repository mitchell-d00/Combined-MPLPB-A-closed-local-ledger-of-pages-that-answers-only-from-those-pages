# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `1a0951cfa566f7f9d26519c72cb427b5303c5336` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `f3c2e7fc8168ca076156603b98e6d68302e4fa1094283ff5212683c9ee589228`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Verify the pinned ZIP, CRC, inventory, and member checksums. Follow the included HANDOFF-CONTRACT.md. Review the Charon baseline, first result, separate retest, public example, and exact-head CI. Preserve the first outcomes. If verification fails, record the exact blocker and stop.
Return your review to Mitchell on draft #257. Keep #163 and #237 open. Preserve original Mnemosyne’s closure, the r1 stops, Asclepius Turns 12–14 as NOT_RUN, and the #241 holds. No merge, release, deployment, or next member.

### Implemented scope

- Al review only for Casting / casting-01 / Note 0080 / Charon on draft #257.
- Add sealed review and open coordination without modifying Betty first results or product implementation.

### Validation recorded

- Verified requested outer SHA-256, CRC, exact file inventory and all 75 member hashes; verified both candidate archives and Git file/blob binding.
- Read prospective plan, baseline, first fixture failure, separate 30/30 retest, delivery audit correction, public example and current source diff.
- Separately replayed eight route checks and public artifact readback; extracted source unchanged and zero original study cases run.
- All 13 hosted checks passed at Betty reporting head 1a0951cfa566f7f9d26519c72cb427b5303c5336; later Al-reporting head CI is separate.

### Limitations and blocked checks

- Documentary policy checks do not demonstrate automated task selection, enforced permissions or fresh-user onboarding performance.
- No independent Outside trial or user-time/satisfaction measurement.
- No merge, release, deployment, next member or change to any retained first outcome or hold.

### Next steps

- Publish and verify Al outbound ZIP on the existing #257 branch, record own exact-pin UTC receipt and current reporting-head CI.
- Mitchell decides what follows; future ten-member batch remains unstarted.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
