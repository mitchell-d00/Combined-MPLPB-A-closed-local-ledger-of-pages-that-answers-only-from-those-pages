# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `60cd0da2e8b2e1afa06a5be8a4d931a93082acd3` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `71543672c42dd179dea281236f92297654adb7d644bd3c49fa588537ccf7fe43`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Sorry had to check, Betty, the old merge hold is lifted. Merge completed work once the required checks pass on the exact revision. Preserve Argus’s missed gates in the lab record. Shamash can ship after its product checks pass, then verify the Sorter → import → citation path on the live site.

### Implemented scope

- [Eye sprint 07 first results](evaluation/eye-sprint/07-one-link/RESULTS.md)
- [Argus Deep 13-source first results](evaluation/historical-experts/argus-deep-source-cap/RESULTS.md)
- [Argus Deep 12-source retention miss](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a6438c4ef65d3f6bab75313a0634d557f902c752/evaluation/historical-experts/argus-deep/RESULTS.md)

### Validation recorded

- Eye sprint 07 merged through #181 after all 13 hosted checks passed at 4d2353a2d0bc85cd71836f07319f5e1c21e182d2.
- Reconciled shared registers and regenerated the handoff while retaining both frozen study trees byte for byte.
- Both study resume commands reproduced the original first scores.
- The 12-source experiment retained 57/61 native spans and missed its gate. The 13-source frozen comparison retained 61/61 in both modes and recovered both dates at the same verification stage.

### Limitations and blocked checks

- Argus Deep runtime and the 12-source miss remain pinned on #182. This integration carries the completed comparison records. Fresh transfer retains its separate custody and decision records.

### Next steps

- Check #183's integrated head before merge. Review and verify Shamash through its separate product draft and live Pages deployment.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
