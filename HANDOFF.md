# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `cec8694482c70be514ff6b8288d02c75a82c053d` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c206fe1527e912c7db5f74b615adcb82cb2a580286af31a2d0a354355ed70a95`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run one separate frozen authentic editorial-reference transfer comparison after #154’s release. Keep the prior first results, ranking, budgets and deployed procedure intact.

### Implemented scope

- [Transfer protocol and sealed packet receipt](evaluation/archival-inspection/editorial-transfer-01/PROTOCOL.md).
- [First authentic transfer results and public receipt](evaluation/archival-inspection/editorial-transfer-01/RESULTS.md).

### Validation recorded

- Verified the reviewer’s sealed packet digest without reading its questions or key. The sealer worked independently of the known grammar and outcomes.
- Verified all 12 exact-head #154 gates, merge tree and remote bytes. GitHub Pages deployed the exact merge. The downloaded wheel and browser reader match it; native positive and withdrawn smoke passed.
- Single separate held comparison retained: 0/3 exact positives in either arm, both controls withheld, and downstream proof stages were unreached. Exact ranking and three existing memorandum contracts matched.
- Replayed the detached first score exactly from both private custody archives.

### Limitations and blocked checks

- One authentic packet with three positive requests and two controls. Separate Codex reviewer in the same workflow. The held materials stay in workspace custody.

### Next steps

- Keep the #154 original result and the independent wording transfer on their separate evidence pins. Use the receipt and custody readback to recover the first score.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
