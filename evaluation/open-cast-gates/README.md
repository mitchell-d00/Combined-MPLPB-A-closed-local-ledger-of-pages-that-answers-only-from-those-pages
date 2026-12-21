# Open Cast-and-gates functional check

Last reviewed: 2026-12-21.

**Simple:** Check whether the actual software recovers current work, retains
failures and lets only authorized, supported work produce a local output.

**Technical:** Nineteen frozen trajectories call the native ledger, Strict reader,
CitedReportGate and WorkStore, measure real files/dispatches/receipts, and recover
state in fresh Python processes under Cast-aligned host-issued seat capabilities.

The [first report](REPORT.md) retains the initial13/19 fixture result, a separate
missing-file stop, and corrected19/19. Three source cases, ten report-gate cases
and six Cast-seat cases matched in the complete delivery. No native engine rule
or expected outcome changed. Failed and indeterminate action outcomes remain
failed and indeterminate in the retained state.

Run openly from the repository root:

```sh
python -m tools.open_cast_gates_v3 --output /tmp/new-open-cast-gates-run
python -m unittest tests.test_open_cast_gates -v
```

The output directory must be new. Python's standard library and this repository's
native source are sufficient; Git labels the source revision. No provider call or
network is used by the nineteen-case runner.

Read the [original protocol](PROTOCOL.md), the [complete delivery protocol](v3/PROTOCOL.md)
and the [role guide](../../docs/TEAMBUILDING.md). The software seats check the native
backing for the Cast workflow. Fresh AI Cast behavior is a separate **NOT_RUN**
exercise; Al inspection never substitutes for M's authorization.

The [attribution note](ATTRIBUTION.md) records that Al chose the earlier short
paragraph ablation. No claim that that paragraph improves chat accuracy is a
premise of this functional test. A component result is not a whole-product score.

For fresh AI sessions, use the [Betty execution kit](../../handoff/al/open-cast-gates-01/Betty-open-cast-exercise.zip), then give Betty’s returned ZIP plus the [Al review kit](../../handoff/al/open-cast-gates-01/Al-open-cast-review.zip) to a fresh Al chat. See the [open exercise procedure](AI_CAST_EXERCISE.md). Each kit starts with its commands and requests a response ZIP.
