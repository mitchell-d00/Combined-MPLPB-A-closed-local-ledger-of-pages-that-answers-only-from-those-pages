# Repository handoff

Last reviewed: 2026-11-28.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `f59973e510f1de15fd5f908acbd2691fdc54c53a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c25b064088fb22707d6a05a46c6060dc497b2f5d9e908d8bed46ee285c53200f`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

I Mitchell approve

### Implemented scope

- [Current Betty Note](evaluation/archival-inspection/frus-literal-01/BETTY_NOTE.md) for the separate FRUS reader sprint.
- Apply the approved prospective J/Opass expectation for P06-2 and add a separate whole-quote boundary control. Keep the [original release failures](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/140) at f59973e5.

### Validation recorded

- Live HTML and all 100 native modules matched verified main 381b7224. Original and synthetic operands, scorer and held hashes are frozen before runtime edits.
- Frozen checkpoint and clean preflight verified. Consumed development recovered 15/15, 62/62 original contracts preserved, 2/2 withdrawal controls held, 10/10 development controls, and 126 focused tests passed. Initial sparse-fixture failure retained.
- Candidate a2bed83d archive isolated preflight 10/10 and first fresh 6/6. Keys and held text stayed outside public Git and the worker evaluator view. Local custody hash verified.
- Seven J/Opass tests passed after restoring the pinned sparse-checkout fixture. P06-2 abstains with both applicable warnings. In the new control both clauses cite, the whole quote has zero claims, and quote_unit_boundary applies.

### Limitations and blocked checks

- Fresh and keys are private. Wampus generic adjunct is the next separate Cryptid repair. Preserve F05 named attribution and independent NOT_RUN labels.
- This test-only approval leaves runtime, workflows, historical scores and the first-fresh artifacts unchanged.

### Next steps

- Require all twelve checks on the exact PR #140 head before merge. Verify Pages bytes and replay the published native distribution. Wampus remains queued separately.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
