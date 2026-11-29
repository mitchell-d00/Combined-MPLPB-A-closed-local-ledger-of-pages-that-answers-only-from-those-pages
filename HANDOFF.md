# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `efd45a8bf1a68bd9d8b6b256f4487fa6f3875046` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `f071dbcc9473c572011aa523e4bc101d970c58823179592744f16909001af9dd`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run one separate frozen authentic editorial-reference transfer comparison after #154’s release. Keep the prior first results, ranking, budgets and deployed procedure intact.

### Implemented scope

- [Transfer protocol and sealed packet receipt](evaluation/archival-inspection/editorial-transfer-01/PROTOCOL.md).

### Validation recorded

- Verified the reviewer’s sealed packet digest without reading its questions or key. The sealer worked independently of the known grammar and outcomes.

### Limitations and blocked checks

- One authentic packet with three positive requests and two controls. Separate Codex reviewer in the same workflow. The held materials stay in workspace custody.

### Next steps

- Wait for #154 exact-head checks, merge and verify its live deployment. Run the pre-release and released runtimes once against the frozen packet, score and retain both first outputs.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
