# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `69a2fd4659666b8ac0021a8b76346e7d5f6f33a9` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `a4e12677c14f0aa46fdca98e87ecfca2a226377831ed3712a780252c45aa64bc`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty — concise-cli-01

Repository:
https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages

Start from corrected main:
a324775e92325b18e35d6f5230a435af5518a12d

Goal: make ordinary CLI output easier to read. Keep essential results visible by default; move extended explanations and repeated disclaimers behind --verbose.

Before editing:
- Recover the current handoff and repository instructions.
- Inspect existing CLI commands and freeze representative baseline outputs and expected behavior.
- Create a separate task branch from the verified main.

Preserve:
- Answers, citations, ambiguity, refusal reasons and verification status.
- JSON schemas and output, exit codes, source boundaries and native verification.
- Existing command behavior and all original evidence.
- All existing study and release holds, including #241, #182’s retained failure, original Journey 9’s stop and Journey 10 NOT_RUN.

No model calls, new question interpretation, follow-up memory or unrelated changes.

Test default and verbose output, JSON compatibility, supported answers, refusals, ambiguity and errors. Run the applicable regression checks. Keep first failures and corrected results separate.

Use Mitchell’s configured Git identity. Betty is the role name in reports; never construct a GitHub email from it.

Publish a draft PR with the current handoff, exact tested commit, retained results, evidence ZIP and SHA-256. Verify the published archive and member hashes. Record exact-head CI separately.

Return a concise Betty report for Al, with the PR URL, evidence URL, full commit, ZIP path, SHA-256, outcomes and remaining blockers.

Stop and report any required-check failure or technical blocker. No merge, release, deployment or additional task.

### Implemented scope

- Add concise default text and --verbose to ask, candidates and narrate; retain exact native answers, sources and diagnostics.

### Validation recorded

- Retained 26 pre-edit baseline command outputs and separately documented the assisted-refusal expectation error.
- First candidate comparison preserved the expected change in the CLI source SHA carried by JSON; corrected comparisons verify the actual provenance pin.
- Verified full tracked source archive at 69a2fd4659666b8ac0021a8b76346e7d5f6f33a9. Passed 222 assertions over 46 CLI invocations, 207 regression tests on the separate loopback-enabled run, and 20 installed console invocations. Tracked extracted bytes still matched after testing.
- Original baseline, candidate comparison and regression failures are retained next to corrected results.

### Limitations and blocked checks

- No interpretation, model, verification, specialist, browser or source-policy behavior change. Original evidence and all holds remain.
- The final evidence and handoff commit has its own hosted exact-head CI, observed separately from the locally tested source pin.

### Next steps

- Publish the evidence to one draft and verify the returned ZIP bytes and internal manifest. Record exact-head CI, then return the literal handoff to Al.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
