# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `d54f16ae141a056b58674ddc6f33e071948b69a7` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c3e8d0f0f55181794c9157f032a9e2c537ddc2f4bf80f5eb9ef368a157a84bc6`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Verify the ZIP and member checksums. Review the host boundary, saved-output
and support bindings, and preservation of the historical result. Record the
exact-head CI conclusions and stop on a required-check failure. Keep all
existing study and release holds.

### Implemented scope

- Al reviewed Betty Note 0079 implementation PR #249 at cb805ee35c3ba58b7c0db3fabcebd0ca47e71b14, its exact tested candidate and retained first/retest evidence.
- Published only Al review records and a checksum-bound review ZIP on the assignment branch. No product or experimental record was changed.
- Reviewed strict host authority, trusted STORE/execution/task/source binding, raw-file hashing domain, current support/read-only semantics and legacy compatibility.

### Validation recorded

- Verified Betty outer ZIP SHA-256/CRC and all 49 member hashes; both inner source archive manifests and every source Git blob matched their pins.
- Verified candidate runtime matches the reporting head and work-package wheel bytes; original first runtime and corrected runtime were identical.
- Al readiness replay passed 17/17. Compatibility replay passed 101/101 with loopback allowed; retained the prior socket-denied replay. An earlier full-disk setup block is documented separately from product outcomes.
- At the retained exact-head snapshot, 11 hosted jobs passed, archive-first and regression were pending and no failure was observed.

### Limitations and blocked checks

- No blocking implementation finding within reviewed native fixed-state scope; required exact-head CI must complete before any release decision.
- Prior first/retest outcomes remain distinct; repeated software fixtures do not establish independent blind performance, semantic truth, delivery, future readiness, atomicity or crash recovery.
- Main merge/release/deployment and existing study holds remain in force under the latest review card. No private Google observation or user/cast chat is published.

### Next steps

- Publish and remotely verify the Al review ZIP on draft #248; cross-link the exact review from #249 without changing its tested head.
- Refresh #249 exact-head archive-first and regression; preserve holds and report any required-check failure to Mitchell.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
