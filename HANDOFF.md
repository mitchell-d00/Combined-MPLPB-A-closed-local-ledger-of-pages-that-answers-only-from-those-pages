# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a7ab6bb7a7448f62866bf79bff78c8c71cf8b061` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `dad5463741f14adba75d50ccbb726a317de4d7c8d34f7272bd9ba373683c3d7d`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Close the Algorithmic Fame smoke test after verifying Judge’s sealed score file. Record arm mapping, runtime pins, score digest and reveal time in the Betty Note. Preserve first scores.

### Implemented scope

- [Current Betty Note](evaluation/archival-inspection/historical-reading-0020/BETTY_NOTE.md). Trace historical reading on the verified release.

### Validation recorded

- Wampus #141 held and verified separately. Al Note 0020 and diagnostic pins recorded before running.
- The source frame, fixed draw, four-family quotas and selection and replacement rules are privately sealed. No detailed #142 outputs have been opened.
- Exact release replay: Scout 0/18 and 6/6 withholds; 22 originals 4 complete, 3 partials, 3 conflicts, 12 abstentions; eight FRUS misses confirmed. Original claim reviews retained separately.
- Fact and direct-link development cases frozen separately. Targeted authentic fact follow-up sealed before runtime edits. Broader transfer design remains separate.
- Recorded conversation end: first draft 1/11, amended bounded wording 11/11 with 2 exact completions. First results retained. Links remain separately frozen.
- Conversation fact and DIRECT-03 each pass 11/11 development. 78 other original FRUS scores, 10 synthetic FRUS and 46 consumed Wampus/Thoth contracts match. Original grades retained.
- Cumulative candidate 078370ea archived and read back. Scout changes only P04-1, originals preserve all 22 and 99 focused tests pass. Separate targeted facts: 4/4, two exact completions and two withholds. Broader and Outside not run.
- Judge’s sealed Algorithmic Fame score and all 16 envelope hashes verified. Both arms scored four correct withholds, two misses, and two uncertain citation checks. Arm identities and reveal time are in the Betty Note.

### Limitations and blocked checks

- Original grade and prior evidence remain pinned. Independent assessment NOT_RUN.
- Prior released failure evidence was visible. Same-operator repair follow-up stays targeted; broad transfer and independent review remain NOT_RUN.
- Outside commitment receipt and custody route pending. Broader transfer and independent evaluation NOT_RUN.
- Imported-text citation coordinates were unverified at scoring. Historical Sprint 4 and independent semantic review remain NOT_RUN.

### Next steps

- Verify the published archive and keep candidate runtime pinned. Record Outside commitment digests and time, obtain approved runner custody, then stage identical-input neutral replay.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
