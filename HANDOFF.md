# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `feb8fad90ffae270931c3b0dbc9e02e29493da8a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `35cc89b8aa794a7ad068484bcbecf88304b19e15e43053e6b9cf41c5121270d6`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

New handoff

### Implemented scope

- [Tartarus-01 authorization](evaluation/comparative-tests/tartarus-01/AUTHORIZATION.md)
- [Tartarus-01 lab freeze](evaluation/comparative-tests/tartarus-01/PROTOCOL.md)
- [Betty Note for Al](evaluation/comparative-tests/tartarus-01/BETTY_NOTE.md)

### Validation recorded

- Read back #168 and pinned main 824d28ce71aafeb69abed1d615cb6081c7aaf365. Checked prospective protocol and fixture hashes before implementation.

### Limitations and blocked checks

- Tartarus is lab-only and synthetic. Original #168 fresh transfer remains NOT_RUN. Host-loss custody and real blind use remain unverified.

### Next steps

- Verify FREEZE-SHA256SUMS and implement the frozen access and restart comparison in the Tartarus-01 draft.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
