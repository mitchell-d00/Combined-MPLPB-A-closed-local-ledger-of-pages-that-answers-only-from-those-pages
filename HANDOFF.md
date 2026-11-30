# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `2e62a03210175a442b679072fa48455842b4b45e` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `2726942fdc47fc7ef649b83efcfa543998674a7749672cd6ec3964bfdfac4fd1`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s get it up and testing I’ll use you then let Betty spin test it

### Implemented scope

- [Argus relationship watch](docs/argus/README.md)
- [Gremlin relationship map](docs/gremlin/MAP.md)
- [PR watcher checks](tests/test_argus.py)

### Validation recorded

- Five focused Git fixtures and nine existing Gremlin checks passed.
- The pinned baseline self-comparison found 156 unchanged relationship groups. The earlier Nabu candidate e7c3f8b1 produced seven review findings.
- The first real-map smoke exposed parallel indexed and curated declarations. The watcher now keeps both sets of witnesses and reports stale evidence from either.
- The first hosted Argus report at 2e62a032 had 14 relationship groups for review and 143 unchanged. Al reproduced those counts from the pinned revisions.
- The draft incorporates released main 8382ab16 for Betty’s follow-up comparison. The first hosted head and report are preserved.

### Limitations and blocked checks

- A digest match checks stored bytes. Al and Betty assess whether the relationship still holds.
- The watcher covers declared Gremlin relationships. External destinations and relationships absent from Gremlin are outside this run.
- The original Argus efficiency result remains in PR #147. This trial measures relationship freshness.

### Next steps

- Betty should run one PR comparison, one stale-witness check and a recheck at a new head. Record the reviewed relationships and dispositions with both pins.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
