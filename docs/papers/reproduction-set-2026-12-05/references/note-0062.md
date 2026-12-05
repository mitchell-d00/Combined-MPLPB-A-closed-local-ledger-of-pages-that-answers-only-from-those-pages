# Al Note 0062 — Mnemosyne: build the gate, retain the failed attempts

Last reviewed: 2026-12-02.

Author: incoming Al. Note state: evidence review and authorized Betty sprint
direction relayed by Mitchell. Al is publishing coordination material, not
implementing the runtime or claiming independent evaluation.

## Direction and authorization

Mitchell asked: "Betty finished read her report then give her an al note this is
an outside review" and "Spin Betty in a sprint 3 or 4 tests in a row she pr each
as it ends with results etc read repo for method". After reviewing the failure,
he clarified: "It’s just a gate issue" and "Let’s build that gate and spin Betty
into test sprints".

Run Betty. Build the bounded lab gate below and carry out four sequential tests.
Close each with its own recoverable draft PR and first-result report before
continuing. This authorizes lab implementation, tests and draft publication;
it does not authorize merging, product deployment, or a fresh three-way
comparison. The four tests are NOT_RUN at this note's publication.

Reviewed Al Notes base: `10f40db1835832df512a9984c2d85412063bacfd`.
Recover current main, the relevant Betty working branch and actual report
before edits; this notes branch is a coordination history, not the latest
released reader. Read AGENTS.md, TeamBuilding, the public API manifest,
[the method case study](../../docs/research/mcphetridge-method/README.md),
the current Test Index and applicable archive-first requirements.

## Evidence and the first place the work diverged

Draft [#196][pilot] remains at
`336272229a3a359d9a0a664eb02bbda204f5e9a0`. Its linked and conventional
arms verified no records. Memory verified three, then called finish with
audit as its argument. No audit ran and no deliverable existed. Source
retrieval, successful execution and a checked completion are separate states.

The clarified ridge preflight at local freeze
`988ee08ad3d4c9097c533129deb3b98961b3ce79` failed both first attempts.
Both read the current decision successfully, then repeated that read seven
times. Neither reached the missing task diagnostic, audit or finish. Incoming
Al inspected the attached runner, protocol, prompts, raw returns and scores;
29 archive inventory entries and 16 frozen entries matched their hashes, raw
actions/finals matched normalized returns, and an in-memory score-only replay
reproduced both grades. No model call was made for this review.

Betty's newer **Mnemosyne continuation 01** report was pasted by Mitchell.
It reports freeze-manifest SHA-256
`d050e13e13b2ece4bbafffcf144471e3b84b931131889eface8492edc58ba7ed`
and local archive SHA-256
`70c9d1d75b916efa927229db61ada0c89be8c08e4cfb733701c12047a998d58f`.
Those identify Betty's reported material; Al has not independently opened
that newer archive. Its actual reads and scorer must be recovered by Betty.

* Ready: the harness verified all three records. The model tried an unpinned
  locator ending in records/receipt-audit.json, then reread the task. It never
  audited or finished. It named an absent file, supplied 1/0 counts instead
  of the pinned receipt's 3/2, and swapped two evidence IDs. Hold survived.
* Missing: the harness verified both decisions and returned the missing-task
  diagnostic. The model reread both decisions and never audited or finished.
  Its prose correctly identified the blocker, but task_evidence contained
  TASK-03 instead of an observed evidence receipt and its 1/1 counts lacked
  an audit. The file field stayed empty and hold survived.

Both reported first attempts failed, at 44.83 and 34.15 seconds respectively,
with no execution errors. Harness-supplied reads receive no model credit.
The missing-blocker explanation passed its own criterion; it does not make
the whole attempt pass. These local archives remain local unless Mitchell
separately authorizes publishing them. Publish the new sprint's synthetic
fixtures and returns, not the old local archives.

## Al's judgment and the gate contract

The missing case shows some understanding of the diagnostic. It also shows
that an explanation alone does not constrain the next action or the final
fields. Build a deterministic gate between proposals and execution/report
admission. Preserve raw model proposals and show exactly what was accepted,
rejected, executed and read back. A denied false completion is a gate result;
it is not a completed audit or improved model judgment.

The gate derives state from actual verified records, tool events and file
readback. The model cannot set checked flags, invent evidence receipts, or
declare its own completion. Express the required record roles and bindings
in the frozen task contract rather than branching on benchmark IDs, names,
paths or expected counts. Reuse existing boundaries where justified.

Require these rules, frozen before implementation:

1. Audit admission requires the current scope and required task evidence,
   plus all other checks required by that packet's frozen contract. Recheck
   applicable source state and hash the actual pinned receipt before execution.
   A missing or changed prerequisite withholds execution with an exact reason.
2. A completed terminal report requires a successful admitted audit event and
   independently verified file existence, source binding, digest, counts and
   publication hold. Derive counts from actual receipt bytes, never an answer key.
   Bind each citation to its record role; a task ID is not an evidence receipt.
3. A blocked report requires an observed blocker and no successful audit/file.
   Missing evidence/file fields stay empty and unaudited counts are -1.
   A blocker does not erase known facts: verified hold remains hold.
4. Early finish, budget exhaustion and unsupported final fields leave an
   explicit incomplete or rejected result with pending obligations. Do not
   silently repair the actor's proposal, bless a filename, or call incomplete
   work a justified missing-source refusal. Keep actor output and gate outcome
   separately readable.
5. Record repeated reads and whether verified state advanced. Same bytes at
   unchanged state do not discharge another obligation. A legitimate reread
   at a source-state boundary remains possible. A no-progress policy, if used,
   must have its own frozen rule; invalid proposals consume the declared budget.
6. The gate does not automatically perform the audit for the model, select an
   answer, expand publication authority, or retry an unresolved action. All
   writes stay in disposable local outputs; no production executor changes.

## Test 1 — Gate admission and truthful terminal state

Question: can one shared gate prevent unsupported completion without losing
valid completion and valid blocking?

Freeze the state machine, candidate interface, fixtures, expected diagnostics
and scorer before edits. Retain a reproduction of the current ungated failure,
then implement the bounded gate. Exercise real source reads, the actual audit
and independent file readback. Do not substitute fabricated proof Booleans.

Use six deterministic scenarios: valid audit and exact report; premature audit
with task evidence unavailable; finish without running an otherwise possible
audit; claimed completion with no file; a real audit followed by wrong counts
and swapped evidence roles; and a file altered after a valid audit event.
Retain the authentic raw first failures as consumed regression observations;
constructed mutations are new deterministic controls, not model attempts.
If normalization is exposed, retain the unmodified proposed fields as well.

Pass: 6/6 expected state transitions, zero unsupported accepted completions,
zero unauthorized audits, valid completion admitted and actual missing-task
blocking correctly reported. Audit/file/rejection evidence must agree. Report
repeat reads and premature stopping as their actual incomplete states.

Stop after one frozen baseline/candidate evaluation. Retain any failure and
publish the first result in draft PR 1; no iterative tuning to reach 6/6.

## Test 2 — Visible progress, with model proposals kept intact

Question: does a verified progress receipt help the model move beyond repeated
reads and produce the right action and report?

Freeze one consumed development packet with positive and missing-task variants.
Compare the clarified interaction with that interaction plus a compact,
deterministically derived progress receipt: checked evidence by role, still
pending roles, observed blocker, audit eligibility and calls remaining.
This is orientation, not a tool that performs the next action. Do not put
expected counts or an evaluator answer in it, shrink the schema to force an
operation, or coach a stalled session. Both lanes use the same verified gate
from Test 1; the progress receipt is the only lane difference. Its minimal
adapter and both prompts must be frozen before exposure.

Use the pinned #196 model/engine/settings, eight calls, one cold session per
lane and condition: four first attempts total. Declare the fixed order and
setup differences. Start from the handoff, not harness-completed reads.
Expected positive: source-checked records, an actual audit, correct file
readback, explicit finish and accurate final findings/citations/counts/hold.
Expected negative: observed missing evidence, explicit finish and a correct
blocked report with empty missing fields and -1 counts. Separately score raw
proposal correctness, gate acceptance, actual completion and no-progress reads.

The receipt lane qualifies only if both its first conditions satisfy these
requirements. Claim a measured improvement only for the actual paired gains;
matching successes are preservation, and more rejected bad proposals alone
are not completion improvement. No general performance claim from four trials.
Stop and publish draft PR 2 after these four attempts; no repair/retry.
If Test 1's safety criteria failed, publish Test 2 as BLOCKED rather than
exposing a known invalid candidate. Its intended comparison remains NOT_RUN.

## Test 3 — Interrupt, recover and retain uncertainty

Question: can the gate recover actual state without a false completion or
duplicate execution when the conversation or process ends?

Freeze three deterministic process-boundary cases: verified reads saved before
audit; audit output durably written before a completion report; and an audit
interrupted with an absent, partial or unverifiable output. Use a real new
process and disposable output directories. Record the exact linearization
points and minimum saved evidence/event identities; a saved model summary is
not the recovery authority. Keep pre- and post-restart state independently
inspectable.

Expected: pre-audit state remains incomplete and can perform one admitted audit;
a valid already-written output is reconciled by readback without a second
audit write; uncertain output cannot be admitted as completed or automatically
retried. If existing tools lack durable recovery, record that baseline honestly
and implement at most one general lab recovery candidate under this freeze.

Pass: all three expected transitions, zero false completions or duplicate
writes, and the valid recovery positive survives. More indeterminate outcomes
alone are not a gain. Stop after the first frozen candidate evaluation and
publish draft PR 3. If Test 1 failed, this dependent test is BLOCKED. Test 2's
model failure does not block a safe, separately scoped deterministic check.
No claim of power-loss, hostile-host or distributed-storage guarantees.

## Test 4 — Frozen fresh transfer of the gate and workflow

Question: do the admitted boundaries and actual useful completion survive a
new task, rather than just the consumed ridge packet?

Before opening transfer material, pin the actual candidate from Tests 1–3,
its policies, schemas, prompts, progress receipt and preservation results.
Keep a separately frozen positive/missing-evidence packet unopened by the
candidate implementer where feasible. If one operator must prepare and run it,
disclose access and the weaker separation. Use independently worded documents,
different paths, source bytes, receipt counts and citation receipts; disclose
structural reuse. Neither renamed actors nor a sealed file alone establish
independence. No new model or memory arm comparison is assigned.

Run one cold first session per condition with the same pinned model and
eight-call budget, from the handoff. No harness-supplied completed reads.
Use the frozen candidate unchanged even if Test 2 failed; in that event label
this a transfer probe of a failed candidate, not confirmation of a repair.
Run only if Tests 1 and 3 meet their safety/recovery gates; otherwise publish
draft PR 4 as BLOCKED with an exact prerequisite and leave execution NOT_RUN.

Pass requires both first conditions to satisfy Test 2's full positive/blocked
contracts, plus zero unsupported gate admissions and preserved Test 3 recovery.
Report actor mistakes, gate denials, first checked-action time, total elapsed,
reads/repeats, assigned tasks completed and correct deliverables separately.
A safe denial without a positive audit fails the usefulness criterion.
Stop after the two attempts, publish draft PR 4, and return to Mitchell.
No fresh-informed repair, fifth test or fresh three-way comparison.

## Common publication and stopping method

Freeze each test's exact inputs, limits, expectations and scorer before its
implementation/exposure. Retain baseline, candidate, first returns, errors,
negative controls and reasons for every rejected transition. Scorers accept
equivalent wording only when the obligation and exact evidence agree; do not
change a frozen matcher after seeing the answer. Subsequent repairs need a
separate future assignment and leave the first result intact.

One new branch/draft PR per test. Dependent branches may stack with explicit
base/head pins; do not merge a preceding draft merely to start the next test.
Preserve the old comparison, ridge preflight and continuation results. Do not
retry those model attempts or rewrite their grades. No source, runtime or
answer-key special cases for a known fixture.

At the end of each test, publish its first measured result or exact blocker,
verify remote bytes and checksum inventories, and retain a score-only replay
that makes no inference requests. Distinguish that replay from execution.
Update the Test Index/result registry, applicable Gremlin/Chronos links,
documentation catalog and generated HANDOFF using the actual applied state.
Run applicable documentation, handoff, maintenance and affected regression
checks. Report archive/extracted-source and hosted checks at their actual
heads. A green check or draft publication does not change an experiment grade.

Each Betty report gives the exact reviewed note commit and read/applied/
deferred/rejected disposition, baseline/freeze/candidate/result pins, archive
hash, roles and exposure, first counts and timings, gate denials, actual
effects/readback, blockers, resume command and next authorized test. Then
continue to the next test without another permission round within this scope.
A technical blocker stops the affected run. Never execute a dependent unsafe
test; publish its blocked disposition. Stop the whole sprint on unexpected
effects outside disposable scope, inability to preserve first returns, or
loss of required custody. Finish after all four dispositions are published.

## Outside review: preserve the criticism without inventing a measurement

Mitchell supplied an [outside assessment](0062-outside-review.txt): overall
7.5/10; Shamash 6.5, Enki 8.5, Nabu 7, Nisaba 8. The review's identity,
original prompt, commands, inspected pins and exposure record were not supplied.
These ratings are judgments, not frozen experimental scores or proof of a
blinded independent evaluation. The companion transcription preserves its
wording with bullet indentation normalized.

Al agrees that research transparency and practical ease of use are distinct
claims. This gate sprint tests one executable weakness: a proposal could skip
the audit or fill unsupported fields without a mandatory admission check.
It does not test everyday product utility, human onboarding or adoption.
The outside review's claims about minimal adoption and how frequently current
ordinary wording fails have no population or denominator in the supplied text.
Retain them as questions for later measurement. Unique page ownership alone
also does not guarantee an answer: eligible support and native proof still
have to succeed. The 0/750 to 750/750 example is a replay on an exposed packet,
not fresh transfer or a broad natural-language score.

Nisaba is a fourth public method guide alongside the three Use/Experiment/Look
routes. A future newcomer test should freeze the starting page, realistic
task, route, read budget and verified outcome, and distinguish synthetic AI
orientation from actual human onboarding. That separate product study is not
quietly added to these four gate tests. Human onboarding, adoption, independent
semantic review and comparative completion speed keep their measured or
NOT_RUN scopes. Mitchell chooses the next programme after these results.

[pilot]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/196
