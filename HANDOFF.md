# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `37e51a3c1cde187d8d1ea4320a25b7e27966db0b` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `0c0f5a0685d4ffaff3cb48ffa60b2a4d3dad52808b28b1e6fb81a89fc229397e`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Test one publisher-reference adapter under Al Note 0032. Score printed pointer recognition first. Compare released ranking, hints off and hints on on a new authentic packet and a fixed read budget. Repeat the late duplicate.

### Implemented scope

- [Publisher-reference lab freeze](evaluation/archival-inspection/concordance-publisher-01/PROTOCOL.md).
- [Pinned lab candidate and resume commands](evaluation/archival-inspection/concordance-publisher-01/BETTY_NOTE.md).
- [First result and artifact hashes](evaluation/archival-inspection/concordance-publisher-01/RESULTS.md).

### Validation recorded

- Pinned the consumed exact pointer and separate nine-record archival packet, detached score, fixed layout, budget and synthetic mutation expectations before implementation.
- Recognition freeze rejected extra printed reference reports. The raw focal pointer resolved in the intact state and withheld in the four modified target states.
- Discovery 10/10 released, 6/10 hints off, 8/10 hints on, zero claims and execution failures. Discovery gate missed. Both first synthetic guards stopped before insertion.

### Limitations and blocked checks

- Lab only. Same-operator evaluation. Argus-01 fresh sealed and NOT_RUN.

### Next steps

- Audit the original pointer reports against publisher bytes. Diagnose and recover the separate synthetic guard with unchanged adapter and frozen native conditions. Preserve the authentic first scores.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
