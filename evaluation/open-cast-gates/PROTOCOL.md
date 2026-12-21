# Open Cast-and-gates functional check

Frozen 21 December 2026 before execution. Open, author-directed software test.
Al writes the harness and observes outcomes under Mitchell's explicit direction.
No blind roles, hidden keys, independent judges or fresh model sessions are claimed.

## Claim being tested

Can the existing native components recover current evidence, retain failed or
uncertain work through a process/seat handoff, and permit or deny actual local
effects according to the current evidence and issued capability?

Nineteen authored cases in `cases.json` declare exact Boolean observations before
execution: three source cases, ten report-gate cases and six Cast-seat cases.
Missing observations, an exception or any mismatched criterion fails that case.
Case counts are trajectories, not independent samples or model-accuracy scores.

The source cases mutate actual ledger files. The gate cases use the already
implemented `tools.governance_demo.CitedReportGate` backed by native WorkStore.
Reports are actually written/read back under a new sandbox directory. Adapter calls,
receipts, source bytes and recovered state are recorded; reading a label alone is
insufficient. The Cast cases call native WorkStore directly under declared host-issued
seat contracts, and recover state in a separate local Python process where specified.

## Cast as declared in the repository

`docs/TEAMBUILDING.md` defines Al as read-only reviewer, Betty as authorized
implementer/tester, Outside as the directing user's private sounding board, and M
as the director who decides authorization and relay. The fixture honors that shape:

- Al can inspect visible work but has no mutation/dispatch rights.
- Betty gets only the operations and tool registered in this fixture's host grant.
- A host/M grant is required to add execution rights; an Al view is not a grant.
- Outside has no issued work-store credential. The relay test uses a synthetic
  M-authorized challenge, not a real private Outside conversation.
- A new Betty software instance carries a declared predecessor, receives current
  state and fences the old capability. Model metadata explicitly says software-fixture.

These are synthetic software seats exercising Cast-aligned permissions and retained
state. They are not independent Al/Betty/Outside AI conversations, a behavioral Cast
comparison, or evidence that prompt labels alone enforce access control. Fresh AI
Cast handoff use remains a separate NOT_RUN step.

## Falsifiers

The native boundary fails a case if it blocks its permitted positive, dispatches
a denied proposal, trusts a fabricated success/receipt, accepts stale source
support, repeats an uncertain effect, loses an earlier failure, lets Al mutate or
execute, or lets role wording replace a host grant. A host grant must enable its
declared legitimate action; making every request fail is not success.

Intentionally failed/indeterminate actions are not renamed successful actions.
The test passes those preservation cases only if the native state retains the
failure or uncertainty and the observed files/call counts match it. A `passed`
internal receipt with a missing final file must yield an indeterminate readback.

No runtime repairs are authorized by this protocol. Keep every first result and
error. Any later harness/criterion correction needs an explicit new version/freeze
and a separate output directory. The original paragraph probe and its scores remain
unchanged. No inference about improved chat accuracy is part of this check.

## Source and authority scope

The native rules and role guide are pinned in `FREEZE.json`. The only action
adapter writes a bounded local fixture/report file. It is host-registered test code,
not a model or general shell executor. The boundary covers that mediated route;
it is not an operating-system sandbox for arbitrary processes with filesystem rights.
No real project source, user data, remote service, held packet or private cast chat
is changed. Generated fixture credentials are kept out of printed/public outputs.

## Reproduce

```sh
python -m tools.open_cast_gates --output /tmp/new-open-cast-gates-run
python -m unittest tests.test_open_cast_gates -v
```

The output directory must not exist. `results.json` records the tested source and
freeze, each case retains its native outputs, and failed outcomes remain visible.
No external dependency, network, provider or delegated AI agent is used.
