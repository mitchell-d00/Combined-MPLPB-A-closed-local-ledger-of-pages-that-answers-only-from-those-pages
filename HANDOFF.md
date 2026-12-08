# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `aee23c9b93cf5984463a62462c96153ac874420f` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `8e1ec5cb4c2053910e38ab6b9b51478cffa345ade4bba4870a51bb38c28d0670`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s do that — Note0085 / conversation-rewrite-01

### Implemented scope

- Close observed resolved-wording-to-policy seam by native delivery checks on both raw and fully bound language before canonical proof, with fresh rechecks.
- Resolve library-prefix caller priority for finite factual fragments while retaining explicit library commands.

### Validation recorded

- Assignment ZIP outer SHA/CRC/exact six-entry inventory and five member hashes verified.
- Original prototype SHA verified;11 source pins at main292e643 verified.
- No baseline or feature qualification executed; no runtime source changed.
- Baseline external oracle14/36 and10/23 reproduced; structured13/36 and9/23; fresh8/24,development5/9,chat4/7.
- Zero network calls; original source bytes unchanged.
- New runtime files compile. No candidate qualification or new test execution yet.
- First candidate extracted qualification35/36,23/23,fresh24/24,development8/9,chat7/7; combined unit51/53. Original results retained.
- No corrected retest executed yet. First candidate scores and unit51/53 retained.
- Separate ef05 replay35/36,23/23,24/24,development9/9,chat7/7 and54/54 units; exact prepared ledger bytes retained.
- Additional direct shared-caller first diagnostic KeyError title retained; new focused seam controls not yet executed.
- aee23 replay35/36,23/23,24/24,development9/9,chat7/7;55/56 units; first library-prefix miss retained.
- Actual typo-to-not-for first policy diagnostic retained with prepared source; final stronger boundary not yet qualified.

### Limitations and blocked checks

- Prepared raw first fresh/development fixture trees were not retained by initial grader; source generators, input declarations, complete outputs and original prototype remain. Corrected retest will retain raw ledgers.
- All independence/scope/hold limits unchanged.

### Next steps

- Apply only declared fixture/retention corrections and explicit command guard, freeze a separate candidate, then rerun exposed developer material separately.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
