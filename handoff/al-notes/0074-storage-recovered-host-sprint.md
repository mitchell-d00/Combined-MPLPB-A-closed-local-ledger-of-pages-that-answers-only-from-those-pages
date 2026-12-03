# Al Note 0074 — Storage-recovered baseline and conditional continuation

Last reviewed: 2026-12-03.

## Authorization and exact starting state

Mitchell directs: **“Let’s spin her again”**, after reviewing #221's incomplete
first baseline and Al's proposed explicit-root storage recovery. Keep the same
Betty session. No new AI instance, human attachment relay or model call is needed.

Start from #221 at `5237cec386accf6404d22894cbfaa3a2d20c50a9`.
The original Note 0073 at `90a65e0c9e848d047c1e76012901442b94796d6b`
stopped correctly: four of six cases were interpretable, both cached-receipt
cases failed in setup, and turns 2–9 were not run. Keep #221, its six first
returns, freeze, score, cursor, archive and all earlier results unchanged.

This is **new successor authorization**, not a retry inside the old freeze or
a change of its grade. Allow at most **nine new first-result dispositions**:
one separately frozen storage-recovered baseline **1R**, followed only if it
qualifies by original turns **2–9**. Counting #221, the record could therefore
contain ten dispositions; #221 remains the stopped predecessor, outside this
new nine-disposition chain. No additional baseline retries or tenth new turn.

## What Al checked

Al verified all 19 published study file identities, 12 freeze and 9 evidence
checksum entries, and reproduced the original score byte for byte: six cases,
four interpretable, baseline prerequisite false. Both exact-head hosted
handoff checks passed. No experiment, model or audit was rerun by Al.

The source extraction was already in `/dev/shm`, but `run.py` creates
`TemporaryDirectory(prefix='mnemosyne-0073-')` without an explicit `dir`, so
its disposable Git repositories were in `/tmp`. Cached-direct failed at Git
commit with a reflog-directory error; cached-restored raised `ENOSPC` while
making the source directory. Only the latter explicitly establishes no space.
Do not claim both failures have the same proven cause or that cache behavior
was observed. Betty's reported free space is a dated report, not a fresh
measurement of her current filesystem or Al's environment.

## 1R — One newly frozen baseline, explicit storage routing

Before freezing, in Betty's current environment:

1. Choose a permitted, writable scratch root on the separate `/dev/shm` volume.
   Use another volume only if it is independently verified and the change is
   documented before freezing. Do not infer permission or capacity from Al's
   filesystem. Never silently fall back to `/tmp`.
2. Record the resolved root, device/mount identity, available bytes and available
   inodes. Require at least **512 MiB and 4,096 available inodes** at the root.
   Declare a bounded disposable-fixture budget of **64 MiB** for this six-case
   baseline; if the scoped extraction/setup cannot fit, stop before freezing
   rather than copying a full repository or deleting retained archives.
3. On that same root run one unrelated tiny storage smoke: create/read back a
   small file and initialize a tiny Git repository with a local commit and
   readable ref/reflog. Use the normal fixture Git settings, without disabling
   reflogs or otherwise masking an error. This is environment preparation,
   separately recorded, not one of the six baseline observations.
4. Probe a new Python child process and record its resolved temporary directory
   and device. Set the chosen temp environment **before** starting Python and
   forward it to children/Git. More importantly, make the new runner pass the
   verified root explicitly to `TemporaryDirectory(dir=...)`. Check each actual
   disposable repository root is beneath the selected root and on its device.
   Keep extraction, fixture scratch, evidence staging and publication paths
   distinguished; an archive's location does not establish the fixture location.

If any preflight fails, retain its diagnostic and stop. Do not start the scored
baseline or cycle through alternate roots after a frozen failure. Preserve user
files and prior archives. Delete only newly created disposable smoke/scratch
state according to its declared lifecycle; first-return evidence is retained.

Create a new study directory/runner beside the original, for example
`21-host-route-storage-baseline`. Change only disposable storage selection,
its preflight/observability and the new attempt metadata. Reuse the exact #221
six-case packet, expectations, worker, host and scorer bytes. Preserve each
case's immediate/restored schedule and original 20-second process timeout.
A helper or new runner may refer to the archived worker and scorer directly;
package those pinned dependencies in the scoped extraction. Do not modify
`20-host-route-baseline` or its old first-result artifacts.

Freeze the selected root policy, environment, runner, dependency hashes,
preflight receipts, packet, action/write budgets and scorer **before** the new
first run. Archive the committed candidate, verify/hash/extract it, and run the
six cases once. Retain actual paths/device/capacity observations, commands,
stdout/stderr, raw first returns and independent file/receipt readback. A raw
score retaining the original scorer's `turn: 1` field is acceptable; label the
new disposition 1R in separate metadata rather than editing the frozen scorer.

**Pass / advance criterion:** all six cases are interpretable under the original
score, all six expected current-capability observations complete, and the
original baseline prerequisite is true. All native setup controls and fresh-
process distinctions must hold. Expect six setup audits / 24 setup actions,
two scheduled output deletions and three restored-report cases; count actual
setup/recovery metadata effects separately. Require zero changes during the
six reporting reads. No report-triggered audit or substitute evidence repair.
Preserve the old terminal events and all historical host/result bytes.

`NOT_SUPPORTED` can satisfy this unchanged-host diagnostic. A complete baseline
does not establish a working current gate, nor does it turn a historical-only
response into a current bypass. The two cache observations must actually reach
the reporting call; setup success alone cannot fill them in.

Publish one new draft with its freeze/archive/raw-return/score hashes, the
original #221 miss linked beside it, exact storage observations and pass/stop
reason. Verify all changed study bytes on GitHub and the exact-head handoff
state. Preserve pending versus passed checks as Note 0073 specifies.

## Conditional turns 2–9 — no intermediate relay

Only after 1R qualifies and remote readback succeeds, continue original Note
0073's turns 2–9 **unchanged**, using the recovered baseline's reporting head
as the immediate predecessor. Its case counts, route/receipt requirements,
freeze-before-first-run order, per-turn draft/readback, diagnostic-baseline
prerequisites, failure stops, custody limits and final table all remain binding.
No new Al approval or human relay is needed between these authorized turns.

Apply the verified explicit work-root policy to every subsequent runner and
child. Recheck capacity/inodes and record actual scratch paths before each
new freeze. A new fixture failure is a technical stop, not another permission
to retry. If a repair or transfer fails, retain it and stop as before.

Keep the original stopped cursor unchanged in #221. Create a successor cursor
with predecessor #221, this note's actual commit, 1R's status and source pin,
completed new dispositions, next authorized turn and stop reason. A later
session must recover from this cursor and actual PR reports, never repeat a
completed run because its conversation was compacted. Record a sourced public
status in the authorized coordination route, without overwriting newer posts.
Apply eyes-closed visibility before reading or posting; keep held work out.

Stop after 1R plus turns 2–9, or earlier at the existing gates. Return the
nine-row successor table (1R, 2, 3, 4, 5, 6, 7, 8, 9), with unrun rows marked
`NOT_RUN`, all exact pins/hashes, independent observations and setup/report/
recovery effect totals. Link the original stopped #221 separately.

No model call, blind packet/judge/reveal, merge, deployment, unplanned repair
or extra disposition. Same-operator structural scope, sequential read boundary,
external producer authentication and untested adapter limits remain unchanged.
