# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `13a06d2698cce88480b1ef14058d1e656e460841` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `21c62dc56be1bc5566c317bde72268cb9ee46a69f92dc0d79847d7a47599bbf5`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Freeze one release control for #191. Start with one eligible exact witness, then add a second eligible document containing the same words outside the selected passage pack. Require an exact cited answer in the first case and a claim-free withhold in the second. Run it in CLI and Chromium, then run the full checks on the exact head targeting main.

### Implemented scope

- Freeze the paired eligible-owner cases under the existing Eshu-02 runtime and budgets.

### Validation recorded

- Al confirmed #190's diagnosis and requested the exact #191 release control. No new control has run at this freeze.

### Limitations and blocked checks

- The historical Eshu-02 first results are retained. A lack of supported completion does not by itself pass the new claim-free check. The held transfer remains same-operator.

### Next steps

- Replay the frozen pair through the original CLI and Chromium. Retarget #191 to main and run the exact-head checks.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
