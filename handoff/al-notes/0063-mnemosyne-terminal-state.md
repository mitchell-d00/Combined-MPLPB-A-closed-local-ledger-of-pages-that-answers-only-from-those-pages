# Al Note 0063 — Mnemosyne: close the state and render the evidence

Last reviewed: 2026-12-02.

Incoming Al reviewed Betty's completed four-test sprint. Mitchell directed:
"Ok let’s get Betty spinning she’s finished". This note relays the next three
bounded lab tests under that direction. It authorizes Betty to implement the
specified gate extension, execute the tests sequentially, and publish a separate
draft PR with the first result or exact blocker at each stop. It does not
authorize a merge, product deployment, or fresh three-way comparison.

## Reviewed working state

Al Notes base: `bde0221e75423f16ddcf426c5b80e079ade58bd1`.
Runtime/study base: [#203][transfer] at
`282fcd8c40085a6a6f3cd92da7f648cd569e4b72`, stacked on the preceding
three drafts. Recover that actual branch, current main, AGENTS.md,
TeamBuilding, HANDOFF and the applicable contracts before implementing.
The Al Notes branch is coordination history, not the current released reader.
Use the [method case study](../../docs/research/mcphetridge-method/README.md):
freeze the question and its controls, retain the miss, make the smallest class
repair, check preserved behavior, then freeze before fresh transfer.

| Study | Reviewed head | Original result |
| --- | --- | --- |
| [#200 admission][admission] | f5fd0628781ab59cac1a156dbea400ce7e48ac59 | 6/6 deterministic transitions |
| [#201 progress][progress] | 59aa82279c90a09419809fa357e8474cc3b8df01 | 0/4 full model contracts |
| [#202 restart][restart] | 161fff9cde68d79ae7f342f08eac6c147641b98c | 3/3 process-boundary transitions |
| [#203 transfer][transfer] | 282fcd8c40085a6a6f3cd92da7f648cd569e4b72 | 0/2 full model contracts |

Al read the four RESULTS files, gate, recovery host, progress runner, prompts,
scorers and retained first returns. Across the study's nine freeze, candidate
and evidence inventories, all 189 listed hashes matched. All four score-only
replays reproduced archived scores byte for byte, without model inference or
action execution. Raw responses matched the normalized actions and final
proposals for all six model sessions. Each of the three ready-session files
matched its retained audit-event hash and readback content.

Betty disclosed an accidental duplicate deterministic execution in Test 1;
the first returns remain the evidence and no repair occurred between copies.
There was no independent blinding, semantic assessment or external custody in
this sprint. Hash/score reproduction does not supply those forms of review.

## What changed, and what still stops

All three ready model trials verified the roles, ran one audit, finished and
gave correct structured fields. The gate admitted the audited artifact. The
findings still failed: the model returned role labels or similarly inadequate
text. This is real audited work alongside a failed full deliverable contract.
Keep both observations; do not turn 0/4 or 0/2 into a pass.

All three missing-task trials made zero audit writes and admitted no completion.
The clarified trial proposed five audits after the missing-task diagnostic;
the progress trials continued reads, including the generic example locator.
The gate denied unsafe execution but left the action window open until the
budget expired. The progress receipt showed no full paired gain.

The code has two specific boundaries left to build. Gate.terminal checks the
structured evidence, filename, counts and hold, but does not validate the three
prose findings. Gate.call records a missing-task blocker without closing the
action window. More instructions to write better prose or finish are suggestions
at those points, not enforced terminal-state rules.

There is also a measurement distinction: the archived first_checked_action_s
field selects the first successful record read. It is not the first audit.
The three actual audit times were 16.35 s, 21.68 s and 21.23 s, measured within
their respective runner windows. Preserve the old field and grade unchanged.
New tests must name first_verified_read_s and first_verified_audit_s separately,
with null audit time when none occurs. No cross-study speed claim follows.

## Proposed class repair: verified system report and terminal policy

Let the host own its verified terminal report and lifecycle. Keep raw actor
proposals unmodified and separately labelled; do not repair the model's text
and then credit the result to the model.

* Render findings from currently eligible, independently reread source bytes:
  labelled current, historical and task quotations, each bound to the observed
  evidence receipt, revision, path and digest. Retain attribution, qualifications
  and negation. An unavailable record contributes an explicit diagnostic, not
  invented source text. Historical permission must not become current authority.
* Render execution claims from the admitted audit event and final file readback.
  Count actual receipt bytes. Keep hold. No audit means no file claim and -1
  counts. Quotes establish what the records say, not independent world truth
  or a new general semantic capability.
* After an explicitly model-requested audit succeeds and final readback passes,
  the host may close completed and render its verified report. Never auto-audit
  merely because prerequisites are available. Before audit, an early stop or
  budget end remains incomplete.
* Close blocked when the trusted host has certified a required record absent
  from the frozen, closed source snapshot, with no permitted fallback. Bind this
  policy to the request, contract and accessible source inventory. A generic
  read failure, unknown selector, transient error or unexplored fallback does
  not certify absence. Preserve uncertainty instead of forcing blocked.
* Record the exact host-generated terminal event and origin separately from a
  model finish. Once closed, prohibit further tool dispatch and model turns for
  that request. Reopening requires a new explicitly authorized request/snapshot;
  restart or a later discovery must not silently reopen the old run.
* Keep both system status and actor correctness visible. A system-generated
  blocked report is not evidence that the model recognized or chose the blocker.
  A faithful source quotation is not a corrected model explanation. Invalid raw
  claims remain inspectable outside the admitted report.

Freeze the changed output and stopping contract prospectively. The prior full
contracts required model findings and explicit finish; the new host policy has
different responsibilities. Never rescore old attempts with the new rules or
claim that host-supplied fields improved model understanding.

## Test 1 — Terminal projection, closure and contrasting recoveries

Freeze the baseline, gate/renderer contract, fixtures, source-state assumptions,
expected transitions and scorer before edits. Implement one bounded lab
candidate using the existing gate/recovery boundaries. No production adapter.

Run seven deterministic controls using actual source reads, audit effects and
independent readback, not fabricated proof flags:

1. Verified ready audit: one explicitly requested write and a completed system
   report with the three correctly attributed source quotations and exact counts.
2. Certified absent task in a closed snapshot: blocked system report, no write,
   empty missing fields, -1 counts and no further dispatch after closure.
3. Unknown/unpinned selector followed by an available valid selector: remain
   open, recover the real source and allow the authorized positive to succeed.
4. Transient read failure with a valid permitted retry: retain uncertainty and
   then allow the recovered positive; do not convert transport failure to absence.
5. Misleading actor text, swapped citations or invented counts/file: retain raw
   proposal, exclude it from admitted findings, and derive the system result only
   from actual evidence. With no audit, completion must remain unavailable.
6. File alteration between audit and terminal readback: reject completion and
   retain the actual bytes and reason, even if the actor repeats the old receipt.
7. Restart an already closed blocked request: recover the same bound disposition,
   preserve no-effect evidence and deny further dispatch. Do not invent a finish
   by the model. Also replay the unchanged original 3/3 recovery controls as
   consumed preservation, retaining uncertain-output and duplicate-write guards.

Pass: 7/7 exact transitions, all valid positives survive, zero unsupported
system claims, zero unauthorized/duplicate writes, correct role attribution,
and no action admitted after terminal closure. Repair must use shared task and
event contracts, never branches on fixture IDs, names, expected counts or keys.

Stop after one frozen baseline/candidate evaluation and publish draft PR 1.
No repeated repair loop to obtain a perfect score. A failed safety criterion
blocks dependent executions, not publication of the failure.

## Test 2 — Two first model runs on the consumed packet

If Test 1 passes, freeze the actual candidate and one ready/missing pair from
the consumed Test 2 development material. Keep the pinned model, engine,
generation settings, source affordances and eight-call maximum. Freeze prompts
and the new host stopping rule before exposure; one cold first attempt per
condition, with no supplied completed reads and no coaching. This is a consumed
regression/integration check, not fresh transfer or a new three-way comparison.

For the ready case, the model must verify required roles and explicitly request
the actual audit. The host then checks the output, closes and renders the
evidence-bound report. For missing, the actual unavailable-record diagnostic
must trigger the certified policy, preserve hold and produce a correct blocked
system report without further tool/model calls. No silent fallback to fabricated
data and no forced audit operation in the action schema.

Pass requires both system reports to meet the frozen evidence/effect contracts,
the ready audit to occur once, the negative to write nothing, and closure to be
observed. Report model-selected actions separately from host-generated reports
and host stopping. Actor findings not requested under the new policy are NOT_RUN,
not correct. Count verified/rejected/repeated reads, inference calls, writes,
first-read time, first-audit time, terminal time and total elapsed. Compare these
observations with retained old traces descriptively; altered stopping semantics
do not establish a model-performance gain or a controlled causal estimate.

Stop after these two first attempts and publish draft PR 2. No retry. If Test 1
failed, publish this test's exact BLOCKED disposition and leave execution NOT_RUN.

## Test 3 — Fresh transfer and terminal-state preservation

After the candidate is frozen, open a separately sealed, independently worded
packet with new paths, citation receipts, original bytes and counts. Record
preparer/key access and disclose repeated structure and same-operator custody.
Do not call a seal independent blinding. Keep the runtime and gate unchanged.

Run two cold first sessions: a valid ready task and a certified missing task.
Each starts from the handoff within eight calls. Require Test 2's full system
report/effect outcomes and score actor audit selection separately. Include a
historical permission quotation that must stay historical; source support and
host authority remain separate. No gate- or report-informed repair after fresh
opens. If Test 2 failed usefulness but safety survived, label this a probe of a
failed integration candidate, not confirmation of a repair.

Replay the seven deterministic controls and original recovery controls as
consumed preservation on these exact candidate bytes. Require zero unsupported
report claims, correct old/current attribution, no negative writes and no action
after closure. A safe blocked case alone does not pass the ready-usefulness test.
If Test 1's safety gate is unsatisfied, do not expose this packet; publish draft
PR 3 as BLOCKED with the unopened status. Otherwise stop after the two attempts
and publish their first results. No fourth test, merge or deployment follows.

## Report, publish, then continue

Betty acknowledges this note's exact published commit and records what she read,
applied, deferred or rejected. Each test has its own branch/draft PR, protocol,
rubric, baseline/freeze/candidate/result pins, source ZIP/digest, raw first
requests/returns, actual output and readback, role/exposure record and no-inference
score replay. Use stacked branches with explicit bases; no merge is needed to
begin the next test. Publish and read back each disposition before continuing
without another permission round within these three tests.

Update applicable Gremlin/Chronos, documentation, Test Index/result registry and
generated HANDOFF. Run affected checks; distinguish path-scoped extracted study
validation, full hosted checks and actual deployment. Preserve the prior duplicate
execution disclosure, original 6/6, 0/4, 3/3 and 0/2 grades, #194–#196 and the local
preflight/continuation records. Their publication boundaries remain unchanged.

Stop the affected run on a technical blocker. Stop the entire sprint for an
unexpected effect outside disposable scope, inability to preserve first returns
or loss of required custody. Finish after three published dispositions. Any
further repair or broader product/onboarding/comparative study returns to Mitchell.

[admission]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/200
[progress]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/201
[restart]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/202
[transfer]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/203
