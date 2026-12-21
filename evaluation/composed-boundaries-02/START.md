# Start here — scoped native reproduction package

Last reviewed: 2026-12-21.

This archive includes the pinned Python native modules, new runner, frozen
protocol/cases, first results, verifier, scope notes and license. It is not the
full MPLPB repository, browser UI or an independent AI comparison.

From the extracted root, Python 3.8+ on Linux:

```sh
python -B evaluation/composed-boundaries-02/verify.py
python -B -m tools.composed_boundaries_02 --output new-reproduction-attempt
```

The first command checks retained results only. The second runs native code,
creates disposable local fixtures, and writes a new result directory. Preserve
its first errors and return the whole directory if asking for assessment. Do
not replace the packaged first runs. No model API key or external dependency
is needed. Only the exact Linux/Python versions in REPORT.md were observed.

Read docs/FROZEN_TARTARUS_HANDOFF.md for any further work-instance handoff.
The first capsule recorded an ordinary open draft. Its source later merged in PR307; no held pilot, temporary
reader/judge or new role assignment is implicit. Do not infer merge, deployment,
new permissions or human effectiveness from the archived pass counts.
