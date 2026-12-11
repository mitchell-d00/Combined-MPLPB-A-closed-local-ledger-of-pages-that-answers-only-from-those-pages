# Repository handoff

Last reviewed: 2026-12-11.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `22af7ae10d7decd4bed57f06aeb9b9d443dd92d8` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `1a0d2e646372fc776e8dea85d3974848b36ad659c4252fa124810e66f83fc6f0`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

I approve. Approval answers Al’s exact question: approve the same nine diagnostic changes for integration head30c387897c47fb20f9043cac1796e18a1bd89b45 and merge PR280.

### Implemented scope

- Freeze public approval before separate post-approval verification.
- Accept only the exact96-record integration proposal and preserve the raw strict87/96 failure.
- Publish verified approval evidence; proceed to the authorized merge without changing comparator or study holds.

### Validation recorded

- Public approval comment7623286637 matches the exact frozen authorization.
- Post-approval verification14:17:17–14:17:18UTC:96accepted,87strict exact,9pinned diagnostic-only,74negative mutations rejected,0unexpected changes.
- Approval packet CRC,inventory and every member hash passed; outerSHA 24f5329c87b1b72e698e372ccda9d898feef01745ae533ce531fe1b141a833a9

### Limitations and blocked checks

- Verification is of existing executed public records, not a new engine run or independent trial.
- Original strict failure remains failed; merge and deployment recorded separately.

### Next steps

- Verify published approval packet bytes, merge PR280 at expected head and read back merged main.
- Keep all existing holds and first failures unchanged.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
