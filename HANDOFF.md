# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ba60a7a62bbad806263c1a693536e0c4d2221dae` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `621e424ebbbd4a3cbc7ac8dece2f247d1cc82be3d3135d177929ab1d44912031`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Get Betty spinning on The original Mnemosyne sprint closed after Turn 9. The give her 9 - 14 a pr after each

Once Mnemosyne is ready we will push it

Call the 2nd sprint Asclepius Mnemosyne

Adding her cult name devices the sprints so they are obviously separate

### Implemented scope

- Prepare versioned Al Note 0077 and a checksum-bound public assignment ZIP for Asclepius Mnemosyne, a distinct second native sprint.
- Use six new dispositions 9R,10,11,12,13,14; preserve original Turn 9 and all earlier first results.
- Specify late-mutation and one actual consumer qualification cycles, independent first-result evidence, conditional progression and a separate draft per turn.
- Keep main promotion/deployment and the separate FT pair/key/judging/reveal held.

### Validation recorded

- Read public #233 closeout and its pinned protocol, packet, runner and actual adapter; reviewed main coordination state. No new native experiment or inference run by Al.
- Independently fetched the original pinned host and verified SHA-256 0d99b8c942ecd50eea878db21505bd703f00232e4822971d991557c0b73f8d80.
- Assignment ZIP passed CRC and outer SHA-256; extracted readback verified all four member digests, note/contract source identity and all six NOT_RUN cursor entries.

### Limitations and blocked checks

- This is an assignment, not a Betty acknowledgment or execution receipt. All six new turns are NOT_RUN.
- The controlled interleaving criterion is prospective; it does not establish arbitrary atomicity or regrade original Turn 9.
- Scoped packet/document checks do not establish product readiness or authorize main release.

### Next steps

- Validate and publish the assignment as a draft; independently verify published packet bytes and return the literal pinned Betty starter to Mitchell.
- Betty acknowledges Note 0077, begins 9R and advances only under its frozen prerequisites and separate first-result draft gates.
- Return the scoped readiness dossier to M and Al; no main merge or deployment in this assignment.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
