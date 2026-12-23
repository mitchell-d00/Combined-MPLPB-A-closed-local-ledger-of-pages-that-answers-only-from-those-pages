# Software interlock observation 01

Last reviewed: 2026-12-23.

This is a native component observation of existing source-support and action
dispatch boundaries, using an original 18-case fixture and a repaired 19-case
fixture with one disclosed posthoc control. It is not a new
gate, AI comparison, penetration test or hardware qualification.

- [Declared protocol and exact case membership](protocol.json)
- [Claims, test names and host assumptions](claims.json)
- [Actual results and retained first attempts](REPORT.md)
- [Final delivery packet replay](final-packet-replay-01/results.json): a separate 19/19 component replay after the ZIP was frozen
- [Focused regression receipt](focused-regression-final.json), with its separately retained first socket-access blocker
- [Test source](../../tests/test_software_interlock.py)
- [Evidence runner](../../tools/software_interlock_observation.py)
- [Operational explanation](../../docs/SOFTWARE_INTERLOCK.md)
- [Architectural observation](../../docs/research/software-interlock/README.md)

## Procedure

The baseline is `38231020084305c9c4b66344fe8a159150b2b739`. Native runtime
code is unchanged. The exact test, runner, protocol and native package files
are frozen into each run before its first case. Outcomes, the original log,
per-case observations and SHA-256 manifest survive whether the run passes
or fails. Temporary local fixtures contain no user ledger or private chat.
Output folders must be new; never overwrite an earlier attempt.

The first setup blocked before cases. Run 01 remains 12/18. Run 02 passes
19/19 after fixture repairs; the original broader work wording is still
withheld. The final runner also treats skipped/unexecuted cases as a failed
observation rather than a complete pass. See the report for its retained run.

```sh
python -m tools.software_interlock_observation --output /path/to/new-run
```

Expected allow: eligible strict evidence is returned; an authorized registered
adapter writes a real local file with matching readback. Expected pre-dispatch
deny: zero additional adapter calls, no first output and unchanged WorkStore
audit/head. Revised sources retain their old version. Failed or uncertain
adapters retain their partial output and attempt state across a new process;
they are not represented as rolled back.

No source/gate implementation will be repaired to improve this observation.
A native discrepancy stops that claim and is reported. A test/fixture repair
must retain the original run, frozen inputs and error, then use a new run.
The case denominator is authored scenarios, not independent people, hosts,
seats, prompts or security guarantees.

## Host and hardware status

Host filesystem permissions, isolation, protection of verifier/reference data,
complete host-wide mediation and hardware protection are NOT_TESTED here.
Those labels state missing qualification; asserting a label in JSON is not a
test of the deployment property. The programmed adapters run with host Python
permissions. These controls establish neither an OS sandbox nor objective
truth nor arbitrary-adapter correctness.

## First hosted documentation stop

The first candidate `8f35ee1c87038b4df1818a3db42705612e3d3323`
failed the existing quickstart constraint because README reached 180 lines.
The [original job output](ci-first-infrastructure.log) is retained. The link
was moved into the existing method paragraph, preserving the fewer-than-180
line limit. No checker, native rule, fixture or expected outcome changed.
