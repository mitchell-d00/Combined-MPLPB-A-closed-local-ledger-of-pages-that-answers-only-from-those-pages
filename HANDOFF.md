# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `b48bae0313d76e83cc9cf8aa946cc7eca6453cb5` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `81bd6fb34fd103e4e2ca0ab5255b31e6b27943b03a3e2b1db852aa7fcd0c4fed`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Read Al Note 0024 and start Pantheon-02 on a separate diagnostic PR. Find the first loss between 17 and 100 pages. Use the same released reader, source bytes, page order, questions, and budgets as Pantheon-01. Run a small frozen set of location questions, both direct links, and withholding controls at every page count in that range. Then run all 77 original FRUS questions just before and just after each distinct limit you find.

### Implemented scope

- [Pantheon-02 Betty Note](evaluation/archival-inspection/pantheon-02/BETTY_NOTE.md).

### Validation recorded

- Frozen the unchanged Pantheon-01 inputs, eight question IDs, inherited comparator, native counter observations and the rule selecting adjacent full replays. No reader execution yet.

### Limitations and blocked checks

- No reader or budget changes. Independent assessment and held historical Sprint 4 remain NOT_RUN. PR #142 remains separate.

### Next steps

- Verify the remote freeze and execute the endpoint equivalence checks before the intermediate sweep.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
