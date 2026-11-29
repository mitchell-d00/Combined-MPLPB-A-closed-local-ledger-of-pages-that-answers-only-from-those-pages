# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a9d4e0604ff70bfe9a16bbe24f88e90d9ca2cecd` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `295fe3b7d42f3ff3b4896a2c632ddae0176351b9caa7bc6f6e24bc30f695df7a`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Diagnose the three #155 misses with faithful wording pairs and fixed source state and budgets. Preserve every first grade. If justified, isolate one parser rule and compare a separate fresh packet.

### Implemented scope

- [Editorial wording protocol](evaluation/archival-inspection/editorial-memo-scope-01/PROTOCOL.md).
- [Consumed diagnostic receipt](evaluation/archival-inspection/editorial-memo-scope-01/evidence/diagnostic-receipt.json).

### Validation recorded

- Two faithful canonical rewrites proved their references on the released reader with exact three-span citations. A third request requires corroboration of a specific proposal and has no faithful pointer-only rewrite. The original #155 score is retained.
- Verified independent fresh seal for two authentic positives, withdrawal and author attribution. Kept the questions and key in private custody. Released baseline withheld on all 15 development cases.

### Limitations and blocked checks

- The new scope is a printed dated memorandum selector for one outgoing editorial reference. No footnote-anchor or corroboration expansion. No production activation.

### Next steps

- Implement the bounded scope binding, archive and verify one candidate, run development and preserved contracts, then open the held packet for its first comparison.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
