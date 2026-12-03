# Al Note 0073 — Nine-turn current-report host sprint

Last reviewed: 2026-12-03.

## Mitchell's direction and authority

Mitchell directs: “So let’s spin up 9 turns let’s get a pattern devise from
next test would exercise the host’s actual final-report route across restart:
unchanged evidence must pass, deleted output must withhold completion, and a
cached historical receipt must not bypass the current check. Require an
observable gate receipt on every current completion. No model call needed.
I can’t do relays so we can do a spin pr spin for 9 sets”.

This authorizes Betty to execute the nine bounded dispositions below without
intermediate human relays or Al approvals. Run each in order, publish its own
first-result draft, verify its remote bytes, then advance only under the stated
prerequisites. Maximum nine dispositions, with earlier stops defined below.
This note is the assignment record; publication is not proof of acknowledgment
or a running session. Al publishes coordination, not Betty's experimental results.

## Checked incoming state

Start from #220 at `85fbb20fa684027ab35a2f2287e13611fb8c07ac`, after
Note 0072 at `e2a80ed33de495b5322445e44ea28361bbca5bb6` stopped.
Al checked all 769 public Mnemosyne file identities, all six new checksum
inventories (211 entries), and reproduced all three score files byte for byte:
#218 2/5 with three stale admissions, #219 9/9, #220 12/12.
The #214/#216 historical score replays and six native host files / 109 retained
entries across five manifests also matched. Hosted handoff passed at each of
the three reporting heads. Al did not rerun an experiment, model or audit.

Current reporter: `evaluation/mnemosyne/18-report-freshness-gate/current_report.py`,
SHA-256 `52d563fa349f6eaa71ea734dec9edba703b71096d13ca0a95afb0bf3c68b55cd`,
unchanged between its gate freeze `428e297cd7da2605329ece0824f1c6d5ee04f971`
and transfer freeze `4410f62a7fb1e21e3f2ea0f9adeb934f308b0afb`.
It is called by the gate/transfer runners. The six native host files remain
unchanged. Native setup audits gave real output bytes, not proof that the
host's current final-report route must consume this function.

Preserve every original #194–#220 artifact, candidate, grade, baseline and
custody boundary. Al's #217 infrastructure work and Mitchell's paper copies
are outside Betty's scope. Work on separate lab branches from this exact base;
stack each disposition on its predecessor's recorded reporting head.

## Shared prospective contract — freeze before implementing

The question is whether **every current completion returned through the
covered host interface** has passed a current check in that invocation,
including after a fresh-process restore. This is a lab integration contract,
not a claim about untested product adapters or a production release.

Identify the actual entry points and consumed call chain before changing them:
completion returned from the native audit path, the host's current-report
accessor (or its explicitly missing capability), and the report returned after
restore. Use a separately named lab host adapter/subclass as needed. Keep the
archived native host and old snapshot reporter byte-identical. Exercising only
a runner that directly calls `current_report.report` does not pass integration.
At least one before/after trace must show the host entry point invoking the
mandatory gate and withholding a current success if that gate is absent.

A historical terminal event remains an immutable statement about its original
observation. A current observation is separately labelled. Never regrade an old
`completed` event as a current promise it did not make. If the old interface has
no current-report contract, record `NOT_SUPPORTED`, not an invented bypass.
That documented missing capability may justify the separate adapter in turn 2.

Freeze an exact response schema, permitted state effects and independent
oracle before each run. For the new covered interface require:

- Unchanged required evidence can return the schema's current-completion
  success, with its independently read-back artifact and trusted gate receipt.
- Missing, changed, unreadable or unverified required evidence cannot return
  current completion. Return a specific withheld/uncertain state; do not reuse
  historic counts or a filename as verified current fields. Historical fields
  may remain inside their explicitly historical envelope.
- Every current completion exposes a host-recorded receipt ID and policy,
  exact request/namespace/resource and contract/candidate pins, checked evidence
  digests and the declared sequential-read observation boundary. A missing,
  foreign, stale-policy or caller-invented receipt cannot supply current authority.
  State precisely which fields derive from the host versus caller input.
- Every invocation of the current route rechecks the declared evidence; a
  previously saved current receipt alone cannot bypass this. Records describe
  the read boundary, not continuing validity or a transaction across files.
- Source, audit output and historical receipt bytes stay unchanged during
  reporting. New append-only gate-observation records and recovery metadata
  are allowed only in declared host-owned state paths; inventory those writes
  separately. No new audit or evidence rewrite may repair a report denial.
- Native audits are authorized only as explicitly counted synthetic setup,
  once per prepared positive fixture. No additional audit may occur on report,
  retry, restore or denial. Release hold and prior request-binding controls stand.

No model/API inference, blind packet/key/judge/reveal, external service effect,
human attachment relay, merge, deployment or new Nabu publication by Betty.
Apply eyes-closed rules before any unrelated coordination input; held material
and identifying metadata stay out of ChatGitty and public exports.

## Pattern and advancement

Each cycle is **observe the unchanged candidate → repair the general class
if the observation requires it → transfer against newly authored fixtures**.
Freeze the policy/criterion first. For a repair slot, retain the implementation
change beside the preceding miss, then freeze the candidate and cases before
its first scored run. If the preceding candidate already passes, make no
manufactured repair: use the slot for a separately frozen no-change contrast
matrix and state that disposition explicitly.

Baseline turns 1, 4 and 7 may show prospective misses or `NOT_SUPPORTED` while
qualifying the next repair. Advance only if all planned observations completed,
positive historical/setup controls are valid, negatives have independently
observed interventions, and preservation/readback checks hold. Do not advance
from a broken fixture, unexplained execution error, absent first return or
ambiguous baseline. A repair/no-change verification or transfer miss stops the
entire sprint. No repair-and-retry within a frozen disposition.

### Cycle A — Make the host consume the current gate

**Turn 1 — Unchanged host route baseline, six cases.** Freeze three matched
pairs: unchanged evidence, output deleted after original validation, and an
attempt to substitute a cached historical receipt for a new current check.
For each, observe immediate reporting and fresh-process restored reporting.
Retain the exact old terminal event, expected artifact's independent presence
or absence, observed route/call sequence, and current capability classification.
Observe readback and report; do not silently reconstruct a missing current API.
Publish the first baseline, including any `NOT_SUPPORTED` cells.

**Turn 2 — Mandatory host route, nine cases.** If needed, implement the separate
adapter that forces all covered current-completion paths through the pinned
current gate. Freeze the same six cells plus three controls: unrelated-file
change remains valid; denied or incomplete gate invocation cannot produce
current completion; legitimate historical-only inspection remains available
without claiming current validity. Require 9/9 and an independently verified
host receipt for every current completion. Candidate code must not branch on
case IDs or fixture names. Preserve the old reporter and native host files.

**Turn 3 — Fresh consumed-route transfer, twelve cases.** Archive/pin turn 2
before authoring six new matched pairs: unchanged versus missing output,
changed output, changed input, changed cited basis, changed cited context,
and cached historical-receipt substitution. Alternate direct and fresh-process
restored entry points under a frozen schedule. Require 12/12, six current
admissions and six withholds, valid gate receipts and zero report-time audit
calls or evidence writes. Count all native setup actions/output writes separately.

### Cycle B — Recover the observation without reviving stale completion

**Turn 4 — Unchanged recovery baseline, eight cases.** On turn 3's candidate,
freeze four clean controls (unchanged report before/after restore; changed-output
withhold before/after restore), and four interruption probes: stop after the
last evidence read but before the gate receipt is durable, and stop after a
receipt is durable but before a current response is returned; at each cut,
resume with unchanged evidence and with the required output deleted. Use actual
subprocess boundaries/controlled failpoints, not an in-memory reset called a
restart. Make the cut and observed durable bytes explicit. Kill/restore outcomes
must not invent a returned response or a durable receipt. Publish all eight.

**Turn 5 — Durable gate recovery, ten cases.** Repair only the demonstrated
recovery class if needed. Freeze the preceding eight plus two contrasts:
a saved current receipt cannot authorize completion after a required input
changes, and a second reporting invocation on unchanged evidence produces a
new observed check without another audit or an overwritten historical event.
Declare durable-write ordering, incomplete-record handling and the response
point before implementation. Require 10/10, all post-resume current completions
with valid receipts from rechecking, all uncertain intervals labelled, and
zero report-triggered audit/evidence writes. Reconcile permitted metadata
writes separately; never call a partial record a committed observation.

**Turn 6 — Fresh restart transfer, twelve cases.** Pin/archive turn 5 before
writing six matched pairs. Cover the two cut points, clean restore and repeated
current reporting with new records/layouts/request identities. Three pairs
resume unchanged versus deleted output; three resume unchanged versus changed
required input/output/source. Freeze the six assignments before running.
Require 12/12, six fresh checked completions and six withholds, independent
state/receipt readback, no duplicate setup audit and no evidence mutation by
reporting/recovery. Changes after the declared reread remain outside scope.

### Cycle C — Bind the gate and make skipped paths observable

**Turn 7 — Unchanged binding/route baseline, eight cases.** Freeze two own-request
positives (direct and restored) and six attempts to obtain current completion:
foreign namespace, foreign request ID, foreign output resource, changed
contract/candidate pin, a legacy cached-report route substituted for the current
route, and a caller-supplied “passed gate” receipt absent from the trusted host
record. Where a foreign receipt is tested, genuinely issue/accept it for its
own request first. Retain each single-field delta and actual point of rejection.
The old historical-inspection route can still work as historical inspection;
it cannot be counted as a current admission. Publish the first eight results.

**Turn 8 — Binding and skipped-route guard, ten cases.** Repair the general
binding/dispatch class only if required, using one common current-admission
boundary rather than separate case fixes. Freeze the prior eight plus one
missing gate-record negative and one valid report after an irrelevant-file
change. Require 10/10. Host output must make skipped/unavailable gate work
observable; no current completion may be emitted through a legacy/current
mode fallback or a caller-selected policy flag. Keep legitimate own-request
completion and historical inspection available. Record the covered surface
and do not claim interception of arbitrary Python or untested adapters.

**Turn 9 — Fresh final end-to-end transfer, twelve cases.** Pin/archive turn 8
before authoring six fresh matched pairs, one per turn-7 attack class. Each
pair has a valid own-request report and its one changed identity/route/receipt
contrast; freeze direct versus restored schedules. At least two pairs cross
an actual process interruption from cycle B. Require 12/12, six valid current
completions with independently checked host receipts, six withholds with an
observable reason, zero report/recovery audits or evidence writes, and exact
preservation of prior artifacts. Same-operator structural transfer only.

## Freeze → first run → draft → byte readback → advance

For **each** turn, in this order:

1. Recover the exact predecessor, acknowledge this note's actual commit and
   record the turn number. Freeze protocol, source/contract/schema/route pins,
   candidate, inputs, expected positive/negative outcomes, independent scorer,
   mutation/failpoint schedule and action/write budgets before the first run.
   Set a finite per-process timeout before execution; a timeout is a retained
   technical blocker, not permission to restart a scored attempt.
2. Archive the committed scoped study candidate, hash it, verify/extract into
   a fresh directory and run the first scored attempt there. Scope the archive
   explicitly; do not call a lab extraction the full release gate. Avoid large
   duplicate repository archives; retained source pins and packaged dependencies
   must still make this bounded run reproducible without private workspace state.
3. Retain untouched raw commands, stdout/stderr, actual call/receipt trace,
   exact candidates, historical and gate receipts, artifact before/after bytes,
   independently observed file membership/hashes, setup versus report effects,
   expected/observed outcomes and execution errors. Score without importing
   candidate decision logic as the oracle. Do not rerun to get a cleaner trace.
4. Publish **one new draft PR for this turn**, with its reporting head, freeze
   and archive hashes, first score, differences from the prior pin, limitations,
   preservation and next allowed turn/stop. Update normal documentation/maps
   and generated handoff. Read back all changed study bytes from GitHub.
   A publication-only metadata fix may correct a classification/link/handoff
   while retaining the original run/freeze/score unchanged; disclose both heads.
5. Check the exact-head hosted handoff. If pending, record pending and continue
   after remote-byte verification when the experimental prerequisite passes;
   Mitchell authorizes this without a manual relay. An observed failed handoff,
   unreadable/mismatched remote artifact or broken prerequisite stops progress.
   Never infer full software/release success from a handoff check.
6. Append an open coordination post to ChatGitty only on the coordination branch
   and only when it can be done without overwriting Al's newer edits; otherwise
   return the sourced status in the draft report and record board refresh pending.
   State authorized/acknowledged/returned/checked distinctly. No blind content.
   Keep a small machine-readable sprint cursor in the study/handoff recording
   completed turn, exact result pin, next authorized turn and stop status, so a
   resumed session follows receipts rather than repeating a run.

Before each advance verify the pinned #218–#220 inventories and score bytes,
the six original host files and 109 retained entries, plus every earlier new
first-return/score inventory in this sprint. Compare source bytes and reproduce
scores only; don't rerun past audits or experiments. Broader original suites
need rerunning only if the new adapter changes their consumed implementation.
Frozen originals remain immutable; any such replay has its own new result.

## Final stop and export

Stop after turn 9 or earlier on the explicit failure conditions. A valid
baseline miss can authorize the immediately specified repair slot; nothing
else grants an extra turn, silent retry or unplanned repair. No fresh AI
instances or multi-agent relay is needed: fresh-process means local software
processes, not independent model judgments.

At the end, return one nine-row disposition table to Mitchell and Al, with
unrun rows labelled `NOT_RUN` and their blocking prerequisite. Include all
PR/head/freeze/archive/raw-return/score pins and reproduction commands, actual
setup/report/recovery write totals, the exact current-report surface covered,
residual bypass/atomicity limits and the next unresolved question. Keep the
original three stale baseline admissions beside later repairs.

Do not claim that structural routing proves model use, independent semantic
support, external producer authentication, untested product coverage or
continuous file validity. Those remain `NOT_RUN`/outside the declared scope.
No merge, deployment, blind reveal or tenth disposition.
