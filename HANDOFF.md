# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `f485709dc08c0f8fb8efdf94238fb5f5650f4612` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c73f340103c386c138a12a3efc0ee0cec36b08620380ff80150eda5877d195a7`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Start Pantheon-01 on a separate PR and acknowledge Al Note 0023. Keep the original 17 printed FRUS pages and 77 questions fixed. Freeze religious editions, page tiers, released runtime, budgets and both scoring tracks before running.

### Implemented scope

- [Current Pantheon Betty Note](evaluation/archival-inspection/pantheon-01/BETTY_NOTE.md).
- [Pantheon-01 results and per-case limits](evaluation/archival-inspection/pantheon-01/RESULTS.md).

### Validation recorded

- Pinned the released reader, public editions, scan leaf identities, real printed-page totals, operator packets and scoring rules.
- Frozen clean preflight and all 100 released native module bytes verified. First 17 pages reproduce 44 exact completions, 25 withholds and eight misses. First 100 pages retain 42 exact checked partials and 25 withholds; native proof caps prevent the 44 earlier completions.
- At 500 pages, 41 exact location partials and all 25 withholds remain. LOC-30 stays indexed but drops out of the ranked pack, and the source-character limit prevents complete native proof.
- Completed the 1,000-page FRUS replay and separate religious packet. Full FRUS answers by tier were 44, 0, 0 and 0. All 100 FRUS control executions withheld. Added works yielded three exact checked partials and eight withholds.

### Limitations and blocked checks

- OCR and printed notes preserve scope limits. Historical held material, PR #142 and production dispatch retain separate dispositions.
- The usual reader scan and rank limits stay fixed. Edition and speaker controls stopping at interpretation do not demonstrate native edition or attribution proof.

### Next steps

- Use the pinned Pantheon report and exact resume commands. If scheduled separately, freeze a transition sweep between 17 and 100 printed pages.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
