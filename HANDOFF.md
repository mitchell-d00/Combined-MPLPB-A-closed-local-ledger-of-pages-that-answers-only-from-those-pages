# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `024f22fb3a93c327628691ff82f956d0ee5eb029` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `124c7f3168d5ab8bcbe43803c3a7c3c92f4b3a4b72f6a0172d9a83d1e7f4ab99`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Measure where Argus spent time first, then test Concordance for witness discovery. Freeze separate comparison and preserve #147 and its held packet.

### Implemented scope

- [Concordance Betty Note](evaluation/archival-inspection/concordance-01/BETTY_NOTE.md).

### Validation recorded

- Argus timing reproduced and split into phases. Final recheck dominates the warm route. Froze public synthetic cases, matched budgets, the independent key, and local held commitments before implementing navigation.

### Limitations and blocked checks

- Lab only. #147 stays unmerged with its fresh packet NOT_RUN. Production and reader packages remain unchanged.

### Next steps

- Implement advisory ordering, run frozen paired discovery and native safety, then gate Concordance held execution.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
