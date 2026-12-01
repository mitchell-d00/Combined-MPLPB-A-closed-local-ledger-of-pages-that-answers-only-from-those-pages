# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `252852cb306a29bba66dd06838215733e7f8ca3b` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `e737c83186ae7c44725fcb90ff03b023c7309b23e2983c1fbe6f052ddc839a5f`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, run Al Note 0053 as the next Argus Deep spin. Preserve #182’s 12-source miss and open a separate draft. The merge hold stays in place.

Give both adaptive and Eyes Open 13 source admissions. Keep the questions, source pins, two-hop and 200,000-character limits, and verification rules fixed. Freeze the comparison before running it.

Check whether each mode retains all 61 baseline spans and recovers both late dates. Record when each mode reaches the named source and when the verified date actually becomes available. Replay the four controls and all seven Strict Ask outcomes. Report reads, bytes, and time separately.

Push and verify the first results. Save the pins, hashes, and exact resume command in the Betty Note. Stop after this comparison or a named blocker. Fresh transfer stays NOT_RUN.

### Implemented scope

- [Betty Note](evaluation/historical-experts/argus-deep-source-cap/BETTY_NOTE.md)
- [First results](evaluation/historical-experts/argus-deep-source-cap/RESULTS.md)
- [Al Note 0053](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a8d1ff86ddd8a87805fd7a8fd9f2c41668f3dd1d/handoff/al-notes/0053-argus-deep-source-cap.md)
- [12-source miss](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a6438c4ef65d3f6bab75313a0634d557f902c752/evaluation/historical-experts/argus-deep/RESULTS.md)

### Validation recorded

- At thirteen admissions, both modes retained 61/61 baseline spans and recovered both late dates. Each returned 65 independently verified spans. Both modes passed four controls and preserved all seven original Strict Ask contracts. Unsupported completions and execution failures were both zero.
- On AD-01 and AD-02, Eyes Open reached the late named source at positions 3 and 3. Adaptive reached it at 13 and 13. In both views the first exact date verification occurred within the crawl after source admission had finished. The date reached the user in the final report after the independent verification expert and closing state check.
- Study freeze 252852cb306a29bba66dd06838215733e7f8ca3b. Study ZIP SHA-256 d895b3250b5c87d20d6645337edc65d777fac34d05b386c0c4cc13c9930a2d85.

### Limitations and blocked checks

- Reused consumed development fixtures. The times describe one run per case and arm.
- Fresh transfer remains NOT_RUN.

### Next steps

- Review the separate draft. The merge hold remains active.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
