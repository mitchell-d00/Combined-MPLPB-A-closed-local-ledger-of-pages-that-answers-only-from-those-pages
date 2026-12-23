# Software interlock observation 01 — retained results

Recorded: 2026-12-23. Developer-authored native component observations.

## Finding

The repaired fixture supports a bounded architectural observation: the named
native interfaces check source support separately from execution permission,
allow the declared valid local operation, reject the specified invalid
requests before adapter dispatch, and retain unsuccessful or uncertain
effects across a fresh-process record read. The final local source run and
extracted component replay each matched 19/19 authored cases. These are
repetitions of the same cases, not independent observations to add together.

The original fixture did not establish that result: its first executed run
was 12/18. Several denials in that run were confounded by an inadmissible
input claim. A passing denial without an allowed baseline cannot isolate
the intended gate. That result remains unchanged beside the repair.

## Source and execution scope

Native baseline: `38231020084305c9c4b66344fe8a159150b2b739`.
All 108 native package Python files in the input freeze matched that revision
byte for byte ([identity check](native-identity.json)). No native gate,
source-support rule, authorization policy or exception behavior changed.
The new code consists of authored fixtures and their evidence runner.

Local runtime: Python 3.12.14 on Linux. Zero LLM calls; programmed fixture
adapters and fresh local Python subprocesses. Actual local file readback is
checked. The supported-version CI matrix is configured separately; no remote
or hardware pass is inferred from the local result below.

## Retained attempts

| Attempt | Result | Interpretation |
| --- | --- | --- |
| [Initial setup](setup-attempt-01.json) | Blocked before cases | The new test imported canonical body projection from the wrong package. Original test/runner/protocol bytes remain in its input ZIP. |
| [Run 01](run-01/results.json) | 12/18; two assertion failures and four execution errors | Revised fields were supplied in the wrong HTML structure. The work fixture used mixed headers and “retired,” outside the finite source-status grammar, so nominal allowed actions were withheld. Several denial passes are not condition-specific evidence. |
| [Run 02](run-02/results.json) | 19/19 | Fixture repair separates admitted work source from exact-field source; nominal valid setups assert allowed readiness before perturbation. The original broader input remains withheld in added posthoc case 19. |
| [Run 03](run-03/results.json) | 19/19 | Same repaired cases; final runner also refuses to call skipped/unexecuted cases a complete pass. No input drift. |
| [First kit attempt](kit-attempt-01.json) | Packaging failed | Requested nonexistent `tools/__init__.py`; `tools` is a namespace package. A following shell command accidentally reran the checkout. Its 19/19 is excluded from archive qualification. |
| [Extracted component kit](archive-replay-01/results.json) | 19/19 | Separate invocation from the second kit's extracted working directory, with PYTHONPATH unset. This is a component archive, not the full repository release gate. |
| [Custody control](custody-check.json) | Pass | Reusing the final run directory is rejected before cases; existing evidence bytes remain unchanged. |

Each executed observation contains its own pre-run input hashes and frozen
source ZIP, original unittest log, per-case observations and member manifest.
The [fixture analysis](fixture-analysis.json) retains the reasons for repair.
The second native component kit contained 112 files; its SHA-256 was
`b96a5982df8121001ebad338e92bfa4e138e5a02c90e41925771feed4d2a6dc0`.

## What passed

- Current eligible exact-field support; absent, competing, changed and
  restricted-source withholds; controlled successor history; canonical
  character-span citations with a non-ASCII name.
- A supported answer without execution permission still produces no adapter
  call or output. A valid dispatch writes a real file, while its receipt
  explicitly does not certify source support or external truth.
- Missing adapter, mismatched effect class, stale revision/head, replaced
  credential, withdrawn dependency and repeated same-action requests stop
  without additional adapter calls or WorkStore audit events.
- A failed adapter and an adapter that writes then raises retain their partial
  files and failed/indeterminate attempt records across a new process. An
  uncertain predecessor blocks another proposed operation of that class.

## Limits

The WorkStore support check has a finite whole-body grammar. The original
broader wording was **not repaired into a supported request**. Case 19 is a
known-input withholding control added after the first result. This is not a
held language test or a measurement of legitimate-request coverage.

The exception control is a programmed adapter exception, not a process kill,
power loss, disk fault or hardware test. Files written before an error remain
present; rollback is not claimed. Same-action suppression is not a universal
exactly-once guarantee for external systems or newly authorized actions.

Host permissions, isolation, trusted-code/reference protection, arbitrary
adapter confinement and complete host-wide mediation are NOT_TESTED.
Hardware protection is NOT_IMPLEMENTED / NOT_TESTED here. Source support is
not external truth, and source support is not action authority. There are no
independent users, live AI assistants, comparative benefits or novelty claims.

This historical receipt records the local observation and extracted component
replay. Full repository ZIP, browser/WASM release checks, exact-head hosted
matrix results and deployment are separate receipts. This report does not
claim merge or live publication.
