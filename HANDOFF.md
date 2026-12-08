# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `18a33a64b5e9b71fc4624ddcd34d724e7d7e579c` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `eb3c5d51e277a372c789f0889137c8b29e692b606c6e6252fd26e63750bf5af4`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Finish up and merge
And we will get set for a seprate Betty chat I’ll relay
Very good and you will stay the Al

### Implemented scope

- Integrate reviewed language#271, backup#267, cleanup#270 and retained Al/Nabu receipts with parent history preserved.
- Strengthen current-status coverage for helper-only drift; add a real restored-collection factual-chat composition control.
- Prepare separate fresh Betty recovery starter; Al remains reviewer and M relays.

### Validation recorded

- Candidate18a33a64 source composition checked against tested parents and frozen sorter.
- Original scoped155/156 history-fixture miss retained. Separate unchanged-source corrected archive2435files/CRC/allhashes passed156/156 and exposed35/36,23/23,24/24,9/9,7/7.
- 123-input status gate passed; zero tracked source changes after execution.
- New final hosted-head full checks remain pending publication; merge/tree/deployment are subsequent.

### Limitations and blocked checks

- Intermediate local merge commits are unqualified; final combined exact-head checks required.
- No general conversation/pronoun-memory, new yes/no inference, public package release or evidence/history migration.
- Native component first results and all retained failures/retests remain unchanged.

### Next steps

- Publish/read back Al combined review and freshBetty0086; wait exact final-head hosted checks.
- Merge if all required final checks pass under M direction; verify merge tree and post-merge Pages/live tests.
- Give M literal fresh Betty starter; Al remains reviewer. All holds unchanged.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
