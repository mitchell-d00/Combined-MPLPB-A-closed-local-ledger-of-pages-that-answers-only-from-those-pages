# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `efc6be2cf98c34434ae3e7dc8c5233ace9325db6` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `498101dc900e3aa7ee0047e42c9ea5017063f3fe377765b19281768e58867034`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

next spin is to pin the watcher separately from the snapshots it checks, then replay both the current draft and the older PR. I published the exact pins and acceptance checks in Al Note 0049.

### Implemented scope

- [Argus relationship watch](docs/argus/README.md)
- [Gremlin relationship map](docs/gremlin/MAP.md)
- [PR watcher checks](tests/test_argus.py)
- [Separate watcher and data pins](docs/argus/README.md#runtime-and-snapshot-pins)
- [Frozen rollout acceptance](docs/argus/rollout-acceptance.json)
- [Pinned replay receipt](docs/argus/rollout-outcome.json)
- [Recoverable replay archive](docs/argus/rollout-replay.zip)

### Validation recorded

- Five focused Git fixtures and nine existing Gremlin checks passed.
- The pinned baseline self-comparison found 156 unchanged relationship groups. The earlier Nabu candidate e7c3f8b1 produced seven review findings.
- The first real-map smoke exposed parallel indexed and curated declarations. The watcher now keeps both sets of witnesses and reports stale evidence from either.
- The first hosted Argus report at 2e62a032 had 14 relationship groups for review and 143 unchanged. Al reproduced those counts from the pinned revisions.
- The draft incorporates released main 8382ab16 for Betty’s follow-up comparison. The first hosted head and report are preserved.
- Verified Al Note 0049 at a5f1b926dbf823ab4f03521eae3078fc27a3d025 and froze both exact comparisons and the retained witness fixture before changing the workflow.
- Archived workflow candidate efc6be2cf98c34434ae3e7dc8c5233ace9325db6 replayed both pairs with watcher d355fc3c67ed3ee81327f46c6d7f7934af02d325 loaded outside the inspected Git stores.
- #172 reproduced 14 review and 143 unchanged across 77 paths with identical Markdown and JSON bytes. #168 reproduced 126 review and 27 unchanged across 72 paths using the same watcher as the selected target runtime.
- The five focused tests passed in both runtime modes. The original stale and refreshed fixture returns matched byte-for-byte, and a missing map on either side identified the exact unavailable revision.
- The first replay harness failed before reporting because its bare object store lacked shallow metadata. Preserved the failure and corrected the harness. The workflow candidate bytes did not change.

### Limitations and blocked checks

- A digest match checks stored bytes. Al and Betty assess whether the relationship still holds.
- The watcher covers declared Gremlin relationships. External destinations and relationships absent from Gremlin are outside this run.
- The original Argus efficiency result remains in PR #147. This trial measures relationship freshness.
- The reviewed workflow reads snapshot blobs separately from its watcher code. The draft uses the audited bootstrap while main lacks the watcher. The older comparison exercises the target-runtime path with a stand-in target pin.

### Next steps

- Verify the hosted Argus workflow at the updated draft head. Leave draft #172 open for Al’s rollout review.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
