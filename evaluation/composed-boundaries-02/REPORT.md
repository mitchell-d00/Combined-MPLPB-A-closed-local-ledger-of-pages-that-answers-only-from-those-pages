# First results — composed native handoff boundaries 02

Date: 21 December 2026. Direct Al-authored development/qualification, not an
independent participant study. Protocol freeze:
`6006f8147135ae5fa64dee1f5a5dfe7d69168c83`; executed harness freeze:
`d93efaf7012fbe7167a1aa69002d090e2f409130`. Native source under test:
`7f07f59d85d4d5b4602a5861358f5702be81350e`.

## Finding in plain language

The tested modules kept their distinctions when conditions changed together.
A report could remain historically completed while its current output was
missing, altered, unsafe, based on an obsolete source, or tied to an old task.
The checked view withheld readiness in those situations. Restoring exact file
bytes recovered readiness only if source and task still matched. Replacing the
reporter capability fenced the old one while allowing the successor to recover
under its issued scope. Reading the handoff did not rerun an action.

All first runs passed without changing native source or amending expectations:

| Runtime on this Linux host | Configurations | Changed checkpoint: valid-ready | Changed checkpoint: required-withhold | Denied recovery-authority controls | Elapsed, one serial run |
| --- | --- | --- | --- | --- | --- |
| Python 3.8.20 | 64/64 | 4/4 | 56/56 | 4/4 | 63.94 s |
| Python 3.10.22 | 64/64 | 4/4 | 56/56 | 4/4 | 72.56 s |
| Python 3.12.14 | 64/64 | 4/4 | 56/56 | 4/4 | 21.44 s |

Each runtime repeats the same 60 factorial composition cases and four authority
controls. These are not 192 independent research subjects. Each composition
case has baseline, changed and restored-file checkpoints. There are 214 recovery
processes per runtime: 180 checkpoint reads, 30 denied predecessor-capability
probes and four denied authority probes. Across the three runs, all 642 recovery
reads left the audit unchanged and invoked zero recovery adapters. The fixture
setup made 60 real report writes per runtime; the denied-control setup made none.
This does not claim no writes occurred anywhere during fixture construction.

## What was actually varied

The joint grid crosses five artifact histories, three source states, two task
revision states and retained/successor reporter credentials. It exercises the
existing ledger, cited-report gate, WorkStore and checked recovery projection in
fresh processes. The gate's existing source answer uses strict mode and internal
source profile. Argus was not varied. Recovery adapters are registered with a
tripwire so an unexpected call is observable independently of the returned
`dispatches_performed` field. Before/after audit digests match for every read.

Historical raw completion is an execution record, not a competing algorithm for
current readiness. It was not scored as a failed prompt baseline. The four
negative authority controls deny recovery access; they are not four AI attempts
to execute harmful actions. Completed-action permission stays false in all
recovered completed cases. This is a bounded composition contract, not broad
natural-language gate coverage or a repair of the earlier 9/13 coverage cost.

## Evidence and retained failures

Frozen protocol/cases and 111 native/harness file hashes are retained. Per-case
first outputs are losslessly compressed with raw and compressed SHA-256 receipts;
first stdout logs and summaries are separate. The offline verifier rechecks
native semantic fields, IDs, frozen expectations and byte identities instead of
relying only on stored pass labels. It is authored by the same operator.

Pre-case setup failures are recorded in setup-events.json and the workspace
note: disk-full sandbox startup, unsuccessful Node cache removal, selection of
an old tracking ref corrected to fetched main, and sparse-staging rejection.
No new matrix case failed. Earlier unrelated native/pilot/comparative failures
remain untouched. Archive qualification is separate from these three first runs.

## What this adds to the open questions

- Q03: adds tested current-readiness/authority composition coverage, including
  legitimate-ready controls. It does not close arbitrary request-language,
  bypassed-executor or whole-product action coverage questions.
- Q04: qualifies this exact composed workload on three installed Python versions
  on one Linux host. It adds no physical iPad/Safari or other-OS observation.
- Q05: provides machine elapsed/CPU/process counts only. The serial run order,
  different bundled SQLite builds and warm caches are uncontrolled; these times
  are not version speed rankings, Argus comparisons, labor or token savings.
- Q06: qualifies a specific composition of native modules within MPLPB. It is
  not an additional external-product or entire-catalog integration result.
- Q02: retains an actual workspace-pressure continuation episode using both
  available context and files. It does not isolate their causal contributions.

Q01's incremental AI review advantage and Q07's independent-operator transfer
were not run here. Prior real Al/Betty/Outside turns remain documented. No fresh
assistant study, fabricated model call, private publication, merge or deployment
follows from these passes. Next owner: Mitchell and Al to review the draft and
choose the next unresolved contrast; no human participation is needed to retain
this completed native round.
