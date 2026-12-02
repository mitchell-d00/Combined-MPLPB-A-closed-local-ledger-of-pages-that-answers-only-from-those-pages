# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `06a9d22ae8164b121d6375480c182a16e51cc4d6` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c0bd7ff2b275966f37fc5248159b19bb82f19f6e69905f501a126515c124dc48`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

How can we fix this before I rebuttal For the sorter, you demonstrated a reproducible repair on a public fixture. The released sorter still skips the unsplit paragraph

Do it

### Implemented scope

- Shamash preview and JSON export show exact UTF-8 excerpts when a physical paragraph exceeds the Sorter V1 statement length limit.
- The supplemental review records the native graph digest and each exact source byte range. It grants no answer authority.
- The base sorter graph and its existing API and CLI behavior are preserved. The hosted Chromium smoke covers the normal preview and download path.

### Validation recorded

- 131 focused tests passed for excerpts, sorter contracts, desktop API and browser bridge.
- The UI script and browser transport checks passed.
- Focused controls checked byte continuity across Unicode and CRLF input, graph parity in both modes, the excerpt cap, the statement length boundary and changed source rejection.

### Limitations and blocked checks

- The legacy sorter still reports its statement budget limit. The excerpts support manual review.
- The reported 40.17% historical explicit coverage on Gelhaus’s private 64-record corpus has no verified post-repair measurement.

### Next steps

- Verify all hosted checks on the exact candidate before release, then confirm the live Shamash preview and downloaded source bytes.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
