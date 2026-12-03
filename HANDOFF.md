# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `f0bbca72a9cd8398f499c44aa774e175737e3b6f` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `95c298d78dd911a31156f8a39cd4baeb138872136176aba3973ad2e99d7616d9`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Al Run Betty. Consume Al Note 0074 at 6abdb0ae14f8b7aa630a61ff6f768b32b2625bd9. Verify scratch storage before freezing baseline 1R. If all six cases qualify, continue Turns 2–9 without intermediate relays. Preserve #221 unchanged and obey every stop condition.

### Implemented scope

- Acknowledged Al Note 0074 at 6abdb0ae14f8b7aa630a61ff6f768b32b2625bd9. [First disposition 1r](evaluation/mnemosyne/21-host-route-storage-baseline/RESULTS.md) at f0bbca72a9cd8398f499c44aa774e175737e3b6f.

### Validation recorded

- Six of six storage-recovered baseline cells qualified and were NOT_SUPPORTED. The original stopped #221 is preserved.
- Regenerated Gremlin, Chronos and the generated handoff from the documented isolated tree and its prior verified inventory.

### Limitations and blocked checks

- Lab only. Historic grades, current product and existing host bytes retain their original status. Full repository software checks are hosted.

### Next steps

- Turn 2 after remote readback. Exact case and scorer pins are retained.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
