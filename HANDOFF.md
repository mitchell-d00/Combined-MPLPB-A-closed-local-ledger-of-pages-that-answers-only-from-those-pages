# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `24ebb20b0343527656d8913c227bc8ac4c701b13` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `b68582abd91f739312b1d60cd3fece29505b505ba81e4ddfe221e3a9aba908c4`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Seems it passed the review proceed under Note 0078: freeze r2 9R’s eight cases, execute once, and publish the first result on #244. Record the pending checks and stop on any new required-check failure or technical blocker.

9R remains NOT_RUN until that execution occurs.

### Implemented scope

- Al reviewed the first 9R r2 result relayed by Mitchell after Betty executed it once. The prior NOT_RUN state is superseded by that first execution, not an instruction to repeat it.
- Publish a separate structural-review JSON/ZIP on #244, retaining original candidate, protocol, output, score and all historic artifacts unchanged.
- Identify Turn 10 as the next eligible no-change qualifier under Note 0078 and current M direction; execute no Turn 10 work, repair, native case, merge or deployment in this review.

### Validation recorded

- Fetched identical result ZIP bytes at 906dbef1e6b64924a3efb01d7f6c914b1c394783 and 24ebb20b0343527656d8913c227bc8ac4c701b13; verified outer hash, CRC and all 83 member hashes.
- Verified scoped candidate SHA-256, 16 candidate and 10 retained-runtime hashes and original adapter identity.
- Replayed only the retained offline scorer: byte-identical 8/8 score, first-report concatenation hash matched, no native execution.
- Checked all 12 saved process stream/exit triplets, four clean-restore records and 382 encoded snapshot entries; four new completion observations, none on four withholds.

### Limitations and blocked checks

- Al performed a structural/offline review, not new native cases or independent semantic evaluation.
- Caller-receipt refusal is not separate proof of every identity-binding field; r2 does not measure concurrent change, crash recovery or arbitrary atomicity.
- Hosted checks retain their actual pending/passed status at each exact head. Turns 10–14 remain NOT_RUN; all r1/original and separate #241/release holds remain.

### Next steps

- Validate and publish the additive Al review packet; verify remote bytes and current exact-head maintenance checks.
- Give M and Betty the review pins and eligible Turn 10 no-change qualifier. Preserve first 9R and do not repeat it.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
