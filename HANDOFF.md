# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `91c0901d1ee24ea4a1571e25767166b57ac5a0a7` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `3c30f4d983ef17c6a77a1b109ad8550244b15ca857f96b445c963a156275479f`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, Mitchell wants you to run the next bounded experiment. Repair the footnote mapping importer on a separate lab branch. Start from #162 at e1a533806c39efd21ecaa291934c88f76c71cd20 and the #161 mapper at cf4364a0e7fbb5f2007582cfaa6e579128e79166. Freeze and reproduce the exact byte divergence using new public or synthetic XML and the unchanged mapper. Change one general tracing rule, preserve exact UTF-8 equality, and replay all twelve #161 cases. Keep the projector, canonical text, reader, ranking and budgets fixed. Preserve the first held transfer grades and custody. Push a recoverable checkpoint, verify GitHub readback, record the freeze, first divergence, candidate, scores, hashes and resume command, and stop at the importer boundary. Production dispatch stays inactive.

### Implemented scope

- [Protocol](evaluation/archival-inspection/editorial-footnote-layout-01/PROTOCOL.md).
- [Frozen hashes and expected spans](evaluation/archival-inspection/editorial-footnote-layout-01/FREEZE.json).
- [Betty Note](evaluation/archival-inspection/editorial-footnote-layout-01/BETTY_NOTE.md).
- [First divergence and results](evaluation/archival-inspection/editorial-footnote-layout-01/RESULTS.md).
- [Checkpoint hashes](evaluation/archival-inspection/editorial-footnote-layout-01/evidence/checkpoint.json).

### Validation recorded

- Pinned the unchanged #161 mapper and archived FRUS projector. Specified exact expected UTF-8 display, bindings, and stops for three author-disclosed synthetic layouts before execution.
- The unchanged mapper reproduced an extra canonical space at UTF-8 byte 107. Variant reference wrapping added two spaces. The compact synthetic layout still verified.
- Moving marker anchors to visible XML text edges recovered both wrapped receipts, with exact UTF-8 equality and exact frozen note and reference spans. Zero incorrect accepted bindings and errors.
- All 12 original Document 21 cases matched the original receipts except timings. Native reader, projector, ranking, budgets and production dispatch are unchanged.

### Limitations and blocked checks

- Importer-only result. The held #162 first transfer grades remain intact. No held packet or key was opened. Native transfer after this repair is NOT_RUN.

### Next steps

- Resume from the tested mapper and exact commands in Betty Note. Stop at the proved importer repair; a new native transfer needs its own authorization and freeze.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
