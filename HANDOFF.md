# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `96841ff74deeb06341eb35dc792ab62453212b0d` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `8159d0c7581f4f5bedbabb90e5136a0683fb041afb906b56a8343d4a2e6dd98b`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Resume #273 with a documentation-only correction. Shorten or relocate the added README explanation to satisfy the existing limit; do not weaken the check. Include the conversation-guide status correction. Preserve the failed commit and logs, regenerate the handoff, and publish a separate corrected commit for fresh CI. Keep the CLI runtime unchanged. Return to Al when checks finish. All holds remain; no merge.

### Implemented scope

- Shorten the README example explanation to 179 lines and preserve its verbose and JSON guidance.
- Record that #271 merged through #272 and separate the shipped status from historical qualification in the conversation guide.
- Keep the CLI runtime unchanged and retain the first reporting commit, its required failure and original evidence.

### Validation recorded

- Retained 26 pre-edit baseline command outputs and separately documented the assisted-refusal expectation error.
- First candidate comparison preserved the expected change in the CLI source SHA carried by JSON; corrected comparisons verify the actual provenance pin.
- Verified full tracked source archive at 69a2fd4659666b8ac0021a8b76346e7d5f6f33a9. Passed 222 assertions over 46 CLI invocations, 207 regression tests on the separate loopback-enabled run, and 20 installed console invocations. Tracked extracted bytes still matched after testing.
- Original baseline, candidate comparison and regression failures are retained next to corrected results.
- The first reporting head 96841ff74deeb06341eb35dc792ab62453212b0d failed hosted regression and archive-first at the existing README limit of fewer than 180 lines. The failed log and receipt were retained.
- Local infrastructure and documentation checks passed for the correction. The CLI entry file still matches both the failed reporting head and the originally tested runtime.

### Limitations and blocked checks

- The original CLI results refer to tested source 69a2fd4659666b8ac0021a8b76346e7d5f6f33a9. The corrected reporting head receives fresh hosted CI.
- All holds remain, including #241, #182's retained failure, the original Journey 9 stop and Journey 10 NOT_RUN. No merge, release, deployment or follow-on task.

### Next steps

- Verify the corrected evidence ZIP from draft #273, record the exact-head required CI and return the pinned handoff to Al.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
