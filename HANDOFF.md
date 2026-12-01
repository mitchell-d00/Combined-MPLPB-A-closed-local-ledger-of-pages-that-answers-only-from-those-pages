# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `4c218e84738112ab391df5a325bcfb076b8e9e67` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `135f578d60fe600f30603d1b9e5397d9ef2e04a70348f0490b6fe9b1d5f77da1`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run the bounded Horae-02 admission price comparison. Freeze exact citation coordinates, run independently worded fresh after pinning, replay Horae-01, and publish a separate draft.

### Implemented scope

- [Horae-02 Betty Note](evaluation/horae/02-admission-fee/BETTY_NOTE.md)
- [Horae-02 results](evaluation/horae/02-admission-fee/RESULT.json)

### Validation recorded

- Baseline 31bedb4758bda1d4e47928988ce3222cfb9ceb6c, canonical freeze 3318cf38795fdc4ea888ab22281e97bb3100e4d0, candidate 4c218e84738112ab391df5a325bcfb076b8e9e67.
- Exact development results 0/7 → 7/7. First fresh 0/1 with zero claims.
- Seven Horae-01 native cases, three CLI order cases per mode and 104 related tests passed.

### Limitations and blocked checks

- Synthetic source fields and same-operator fresh wording. Generic additive-amount routing bypassed the fee verifier.

### Next steps

- Review the separate draft at the first fresh miss. The Betty Note records the exact resume command.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
