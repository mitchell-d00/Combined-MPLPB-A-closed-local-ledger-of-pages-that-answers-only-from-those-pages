# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `650772edc4e1212ea4bb09609138f5ca64b1d004` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `89f46f4cbe2890c2e0f626ef66a09c8d38a9a97c51107282fcdb2529db6ba309`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Test one publisher-reference adapter under Al Note 0032. Score printed pointer recognition first. Compare released ranking, hints off and hints on on a new authentic packet and a fixed read budget. Repeat the late duplicate.

### Implemented scope

- [Publisher-reference lab freeze](evaluation/archival-inspection/concordance-publisher-01/PROTOCOL.md).
- [Pinned lab candidate and resume commands](evaluation/archival-inspection/concordance-publisher-01/BETTY_NOTE.md).

### Validation recorded

- Pinned the consumed exact pointer and separate nine-record archival packet, detached score, fixed layout, budget and synthetic mutation expectations before implementation.

### Limitations and blocked checks

- Lab only. Same-operator evaluation. Argus-01 fresh sealed and NOT_RUN.

### Next steps

- Archive the committed candidate. Run the consumed recognition diagnostic, detached score, frozen discovery comparison and synthetic duplicate guards exactly once.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
