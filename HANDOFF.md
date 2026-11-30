# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `bb373507bc1ee5ad496d495a6638f990f54209cd` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `51cf0669c6dc60fdf783ea90b6be91339fb50eee67f7c0123da9eb7ab096a4bf`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Mitchell authorizes continuing verified editorial-footnote blockers from #167 at 33b00620568f96fbd1a4a83f47d8e617d390d4fc. Push an initial verified resume checkpoint before edits. Freeze then reproduce the provenance mismatch and fix only packet preparation. Require verified receipt and exact spans on matching inputs and pre-native refusals on wrong revision and changed bytes. Continue straight to a separate frozen transfer when preflight and durable outside-workspace private custody pass. Preserve all first returns, required historical contracts, and earlier held material. Make every checkpoint recoverable, verify GitHub readback, and keep release and production outside the sprint.

### Implemented scope

- [Initial resume and custody checkpoint](evaluation/archival-inspection/editorial-footnote-provenance-01/BETTY_NOTE.md).
- [Prospective protocol](evaluation/archival-inspection/editorial-footnote-provenance-01/PROTOCOL.md).
- [Frozen fixture digests](evaluation/archival-inspection/editorial-footnote-provenance-01/FREEZE.json).

### Validation recorded

- Verified the base #167 head, checked its original result and asserted the native fresh stage was never reached.
- Committed new synthetic matching, wrong revision and single changed byte inputs and exact spans before execution.

### Limitations and blocked checks

- Initial checkpoint. No new run or edit to preparation/runtime. External private custody for the next packet is pending.

### Next steps

- Run the frozen mapper reproduction and record first outcomes before changing packet preparation.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
