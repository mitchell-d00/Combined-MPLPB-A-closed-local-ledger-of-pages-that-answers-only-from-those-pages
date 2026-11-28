# Repository handoff

Last reviewed: 2026-11-28.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `265f1f7e4b0c31592018084d6250bb6a9084f851` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `943162a61ccdf59ff74d600f5c52f4a72c068a0b9a45f0fc2a43884baba5eae8`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Give Betty her next tests, bring up Chronos, and make Chronos and Gremlin discoverable.

### Implemented scope

- Coordinates the Chronos lab checkpoint and a later FRUS location/header diagnostic through Al Note 0016.

### Validation recorded

- Verified main, PR #136 exact-head checks and merge-tree equality, public results, note 0013, active drafts and Pages status.

### Limitations and blocked checks

- Chronos implementation, navigation checks and reader diagnostics are assigned to Betty. Pages was in progress at this readback.

### Next steps

- Betty acknowledges notes 0013 and 0016 and implements the read-only Chronos checkpoint with a shared Gremlin navigation entry.
- Use the existing Gremlin guide at docs/gremlin/README.md and the Chronos design at handoff/al-notes/0013-chronos-timeline-companion.md.
- After the recoverable Chronos checkpoint, trace the 15 original FRUS location/header misses in a separate diagnostic branch.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
