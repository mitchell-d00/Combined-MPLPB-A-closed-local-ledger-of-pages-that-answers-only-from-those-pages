# Repository handoff

Last reviewed: 2026-12-13.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `bdde4d9737ea281f85f9d2a85dd3611a559235b6` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `d9584a1a64911e5a92e68eeaece93f76e912e2ab159703762fdbecd4d9232f3b`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

If it’s ready to ship let’s  push and merge

### Implemented scope

- Review exact reporting commitbdde4d9737ea281f85f9d2a85dd3611a559235b6 and tested runtimea464d2c4179461e796b4f589e2c16613b0932ab1 without changing Betty’s branch.
- Verify correction packet, prospective freeze, original33-case history, nine provided replays and independent coverage contrasts.
- Publish a fixed-head Al pass for the reviewed typed/manual-assisted scope and return to Mitchell for shipping authorization.
- Mitchell authorized shipping after the completed Al qualification; preserve this review separately and integrate through normal required gates.

### Validation recorded

- Correction ZIP CRC, exact75-member inventory and all74 hashes passed; three public source hashes match tested/reporting commits.
- Protocol/inputs/expectations unchanged since freeze; evaluator at freeze is original pre-correction source.
- New13/13 and seven extracted regression methods pass. All9 supplied replay paths and8 new synthetic coverage controls pass.
- Original33/33 reproduced byte-for-byte on original runtime; revised legacy score30/33 with three unknowns recorded separately.
- All16 exact-head GitHub check runs pass. The earlier completeness blocker is resolved in the reviewed scope.

### Limitations and blocked checks

- No merge, shipping, deployment, held-study execution or Nabu publication performed.
- Same-operator qualification and separate Al review do not establish independent certification, autonomous auditing or source authority.
- Saved smoke metadata is a bounded observation through296; no new full live historical audit is claimed.

### Next steps

- Publish the verified review and approval receipt, recheck exact head and normal gates, merge PR295 and verify public main.
- Reconcile README PR296 onto actual merged main and qualify its exact integration head.
- After verified Themis shipping, complete the queued Nabu card and clay tablet with literal function, reviewed evidence and limits.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
