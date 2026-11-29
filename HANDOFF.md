# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `7b44210db26978e3d215e30d37fafbe9e598207e` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `7264a6310f764e3c17bde55a6feba0fdab944968931d110f5411873925ad9d18`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Start Pantheon-01 on a separate PR and acknowledge Al Note 0023. Keep the original 17 printed FRUS pages and 77 questions fixed. Freeze religious editions, page tiers, released runtime, budgets and both scoring tracks before running.

### Implemented scope

- [Current Pantheon Betty Note](evaluation/archival-inspection/pantheon-01/BETTY_NOTE.md).

### Validation recorded

- Pinned the released reader, public editions, scan leaf identities, real printed-page totals, operator packets and scoring rules.
- Frozen clean preflight and all 100 released native module bytes verified. First 17 pages reproduce 44 exact completions, 25 withholds and eight misses. First 100 pages retain 42 exact checked partials and 25 withholds; native proof caps prevent the 44 earlier completions.
- At 500 pages, 41 exact location partials and all 25 withholds remain. LOC-30 stays indexed but drops out of the ranked pack, and the source-character limit prevents complete native proof.

### Limitations and blocked checks

- OCR and printed notes preserve scope limits. Historical held material, PR #142 and production dispatch retain separate dispositions.

### Next steps

- Finish the 1,000-page paired FRUS and separate religious returns, publish their first scores, and verify the full checkpoint remotely.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
