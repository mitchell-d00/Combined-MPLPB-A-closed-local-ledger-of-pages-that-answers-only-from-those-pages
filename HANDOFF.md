# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `2c3e2117f511e69e9369577e2750d44749b8cc59` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `abe51af63530b6117ba9f1207591362e712aae60b1082e6ead2057ec022a9b30`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Test one publisher-reference adapter under Al Note 0032. Score printed pointer recognition first. Compare released ranking, hints off and hints on on a new authentic packet and a fixed read budget. Repeat the late duplicate.

### Implemented scope

- [Publisher-reference lab freeze](evaluation/archival-inspection/concordance-publisher-01/PROTOCOL.md).
- [Pinned lab candidate and resume commands](evaluation/archival-inspection/concordance-publisher-01/BETTY_NOTE.md).
- [First result and artifact hashes](evaluation/archival-inspection/concordance-publisher-01/RESULTS.md).
- [Read-only byte audit and supplemental guard results](evaluation/archival-inspection/concordance-publisher-01/SUPPLEMENT.md).

### Validation recorded

- Pinned the consumed exact pointer and separate nine-record archival packet, detached score, fixed layout, budget and synthetic mutation expectations before implementation.
- Recognition freeze rejected extra printed reference reports. The raw focal pointer resolved in the intact state and withheld in the four modified target states.
- Discovery 10/10 released, 6/10 hints off, 8/10 hints on, zero claims and execution failures. Discovery gate missed. Both first synthetic guards stopped before insertion.
- Diagnosed the failed synthetic precondition from generated URL headings and the oversized guard chunks under the archival cap. Prospective supplemental setup uses relative synthetic IDs and the original 63000-character navigation cap.
- All four reported publisher tags verified against frozen original XML. The 113-to-114 focal disposition matched across all five states. The original frozen score and authentic miss are preserved.
- Both synthetic-only replay controls admitted one initial publisher hint and demonstrated exact native success parity, source-change withholding, then ambiguity on a fresh census of two targets. Four existing native link checks passed.
- Verified #150 Pages publication completed. The publisher adapter remains lab-only.

### Limitations and blocked checks

- Lab only. Same-operator evaluation. Argus-01 fresh sealed and NOT_RUN.

### Next steps

- Recover the first score and guard receipts via the pinned Betty Note. Keep the authentic transfer gate open. Any further adaptation or discovery comparison needs a separate prospective freeze.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
