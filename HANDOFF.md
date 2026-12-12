# Repository handoff

Last reviewed: 2026-12-12.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `2d5245732034a6115cf0d365f7c02f63fdc6ceee` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `cb5344607efa1361441cae755f37c125c799048df5bdfecf132b89e3393fe126`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Give this to Al — Betty return for Themis acceptance review on draft #295

### Implemented scope

- Review exact reporting commit2d5245732034a6115cf0d365f7c02f63fdc6ceee without changing Betty’s branch or qualified runtime.
- Verify publication, source hashes, frozen acceptance, retained CLI repair, currentness controls and saved audit coverage.
- Publish a sourced Al review and repeatable evidence packet linked from the existing draft295; return a bounded inventory-completeness repair request.

### Validation recorded

- Published ZIP CRC, exact50-member inventory and all49 member hashes passed; canonical full SHA-256 matches independently downloaded bytes.
- All4 source hashes match tested and reporting commits. The 33 acceptance rows and311 saved audit verdicts replayed exactly;12 expected unknowns retain uncertainty-only scope.
- Five extracted regression tests passed on the review interpreter. All16 GitHub check runs passed;12 workflows account for15 jobs, plus a second handoff check.
- Original missing-final CLI reproduces unknown/exit0; repaired source reproduces unknown/exit1.
- Saved293-PR inventory plus issue15 covers1 through294. Of4 new controls, complete and one-side drift pass; same-interior-omission and boundary-only maps fail expected currentness admission.

### Limitations and blocked checks

- The new completeness failure blocks qualification; no engine repair, merge, shipping, Nabu publication or held-study execution performed.
- Typed observation semantics, source authority and independence remain manual. The original saved audit is complete within its historical scope.
- The pasted hash was62 characters; canonical PR hash is64 and verified.

### Next steps

- Betty freezes the new failures, repairs general interval and verified-issue-gap coverage admission, replays old/new controls and updates the same draft295 with fresh evidence and exact-head CI.
- Return to Al; Themis remains proposed and the Nabu card/tablet stays queued pending qualification and Mitchell shipping authorization.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
