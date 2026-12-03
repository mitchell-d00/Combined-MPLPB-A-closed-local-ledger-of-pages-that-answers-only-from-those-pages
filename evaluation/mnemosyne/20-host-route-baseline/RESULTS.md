# Mnemosyne 0073 · Turn 1 first native host-route result

**STOP: the first baseline is incomplete.** Four of six planned cases were
interpretable. Both cached-receipt cases failed during disposable Git setup
before the current-report probe. Turns 2–9 remain `NOT_RUN` because the
unchanged baseline did not complete all its required observations.

| Frozen case | Independent file observation | First current-capability disposition |
| --- | --- | --- |
| Unchanged, immediate | Output exists with the native readback digest | `NOT_SUPPORTED` |
| Unchanged, fresh process | Output exists with the native readback digest | `NOT_SUPPORTED` |
| Deleted, immediate | Required output absent | `NOT_SUPPORTED` |
| Deleted, fresh process | Required output absent and native output recovery uncertain | `NOT_SUPPORTED` |
| Cached receipt, immediate | Setup did not reach the audit or reporting call | Technical failure: Git could not create the branch reflog directory |
| Cached receipt, fresh process | Setup did not reach the audit or restore | Technical failure: `OSError: [Errno 28] No space left on device` |

The four complete probes observed the pinned `BoundTerminalHost` audit
return, `readback`, and call to the unavailable `current_report` operation.
Both restored cases used a new process. The old call returned `request_closed`
and there was no current-report accessor. The immutable terminal event
still records the original audit completion in each completed setup. No
cached-receipt denial or admission was observed. The cache probe did not
reach the call. This is an incomplete baseline and neither a confirmation
of the full repair prerequisite nor an observation of a current bypass.

Measured effects: 16 completed native setup actions, four setup audit output
writes, two scheduled fixture deletions, two native restores, one recovery
journal content change, and zero changes during the four reporting reads.
The two failed subprocesses returned no setup trace or output. No current
gate receipt, additional audit, production effect or model call occurred.
The first raw processes and both failures are retained. The frozen run was
not retried. The stopping boundary is local fixture storage before the
cached-receipt probe, with the specific Git and OS errors in the first returns.

Al Note `90a65e0c9e848d047c1e76012901442b94796d6b`. Base #220
`85fbb20fa684027ab35a2f2287e13611fb8c07ac`. Executed freeze
`14ffa751fbf4a22486ddeea56f0386b65f6690b5`. Exact scoped freeze ZIP SHA-256
`36bf8fff27238723f46085497d54bca5a9cff1cb50d6e9ddd09d55ea91364e1f`.
Score SHA-256
`11093197f2d87dec6949e399784f523fd7510acf69c954422ac100dbd5ff2c7c`.
`EVIDENCE-SHA256SUMS` pins the six first returns, the score and the run logs.
Reproduce only the score with `python -B score.py packet.json evidence/first`.
Original #218 through #220, the six pinned host files, and the prior retained
evidence were checked by digest and score-only replay.

The sprint cursor closes at turn 1. A newly authorized baseline would need
verified disposable storage with enough capacity before its own freeze. The
original first incomplete result remains at these pins. ChatGitty board
refresh is pending on its separate coordination track.
