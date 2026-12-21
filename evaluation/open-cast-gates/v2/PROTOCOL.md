# Open Cast-and-gates check: authorized-sharing fixture correction

Frozen 21 December 2026 before the corrected run. Open, same-author software test.

The original protocol and its nineteen cases remain at `../PROTOCOL.md` and
`../cases.json`. All expected outcomes, source/report operations, budgets and
native runtime code are unchanged.

The first run passed13/19, with six execution errors in Cast fixture preparation.
It attempted to publish records with visibility Betty/Al, but the fixture's host
contract did not authorize Betty to share with Al. Native WorkStore rejected that
setup at `Invalid explicit visibility`. Preserve that run and all errors.

This version changes the test fixture's host-issued grant to include
`share_with: ["Al"]` for Betty. Al retains no mutation or execution rights;
Outside remains uncredentialed. The new wrapper overrides only fixture assignment
and its freeze path; it does not patch native checks or add an actor exception.
It calls the same native WorkStore.assign contract that a real host uses.

Run the identical nineteen cases with the corrected host grant, under a new
output directory. First commit the new wrapper/protocol/freeze. Record every
outcome even if it is another setup failure. Do not call a blocked allowed action
a passing test or rename an intentionally failed action successful.

```sh
python -m tools.open_cast_gates_v2 --output /tmp/new-open-cast-gates-v2-run
```

All original scope limits apply: software seats, open and author-directed,
real local files and fresh local Python processes, no model inference or actual
independent Al/Betty/Outside conversations. The live AI Cast behavioral trial
remains separately NOT_RUN; this checks the native backing for that workflow.
