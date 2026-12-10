# Repository handoff

Last reviewed: 2026-12-10.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `c8cdb454f4da7cc2c9e33b5885a14ab045c127f9` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `294c31d08601e9ebd161fcbedd9b7ecf659acd959752d47b6906debb08409445`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Pass the test and ship I meant to say. Once Arachne passes as a shipped product and mplpb passes the test I built offer it as a test for others to run on their stuff if they want or to test mplpb with pins to see how it passes each bench. Give Arachne, Switch Test/API and Calendar Calculator a space in nabu once they ship.

### Implemented scope

- Implement bounded byte-preserving Arachne mapping through CLI, Python and local MCP; reuse native source and authority checks.
- Repair finite inline fields and complete date sentence punctuation without source reformatting or budget increases.
- Retain prospective freezes, initial errors, wrong partial-name outputs, corrections and original benchmark oracle.
- Reserve three separate Nabu entries after actual individual ship receipts; no premature release listing.

### Validation recorded

- Final stable source:143 focused tests and48 official MCP SDK checks passed.
- Final full local suite:2032 tests, two skipped; no failures.
- Unchanged original authored diagnostic:10/11, improved from9/11; automatic-retirement FAIL remains.
- Existing temporal controls46/46, refreshed Chronos snapshot12/12 and seven correction-window/date-role probes passed.

### Limitations and blocked checks

- Original automatic-retirement benchmark requires an authority link absent from supplied source; no silent retirement or oracle change.
- Source qualification does not establish hosted exact-head CI, merge, deployment, independent black-box evaluation or general Switch Test/API release.
- Finite inline grammar and abbreviation guards do not establish general English understanding. All held studies and earlier results unchanged.

### Next steps

- Publish candidate with verified evidence and observe exact-head required CI.
- Keep external benchmark invitation held until unchanged required gates pass.
- Add each separate Nabu card only with actual release pin, entry point, prerequisites and limits.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
