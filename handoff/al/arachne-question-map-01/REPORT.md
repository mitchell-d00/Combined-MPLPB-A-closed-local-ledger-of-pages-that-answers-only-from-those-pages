# Arachne question-map-01 — qualification and retained diagnostic

2026-12-10. Engineering by Al under Mitchell's direction. Base main:
`c8cdb454f4da7cc2c9e33b5885a14ab045c127f9`.

## Outcome

The final candidate passed 143 focused tests, the official MCP SDK's 48 checks,
and the full local suite (2,032 tests; two skipped). The unchanged original
four-gate diagnostic improved from **9/11 to 10/11**, not an overall pass.
Only the automatic cancellation/retirement case remains failed. Required hosted
exact-head ZIP/regression checks, merge and deployment are separate receipts.
This report is not a release receipt or independent black-box certification.

## General failure and bounded repair

An original 17,592-character paragraph glued an explicit Name field to later
sentences and a time field. The native line parser could not separate them.
Arachne uses Shamash's bounded excerpt iterator with overlapping inspection
windows, locates explicitly punctuation-delimited fields, and retains exact
original-body spans and file hashes. It inserts no whitespace and changes no
source bytes. Native same-body entity, scope, quotation, conflict, profile,
freshness and atomic-witness checks still determine support.

The separate source-to-question mapper emits possible literal-field and clock
question families, plus proposed D6 calendar plans from complete Date fields.
Every map says answer_supported, truth_verified and execution_authorized are
false. Plans require caller role confirmation and fresh native verification.
The CLI, Python and local MCP interfaces expose the map. No new browser API,
autonomous authority interpretation or unrestricted question generation is claimed.

A single terminal sentence period on a complete supported date is accepted
without changing citation bytes. The original two recorded dates now give an
8-day interval. This arithmetic supplies no supersession or execution authority.

## First outcomes stay beside corrections

- Prospective policy, independent wording contrasts and initial test source were
  frozen before implementation. Baseline: six methods, 14 subtest failures and
  two missing-module errors. First implementation passed those six methods.
- Additional contrasts then found an overlong counter-field being dropped and
  a map that returned no fields for generic wording. Those first failures remain.
  Incomplete locators are now retained and cannot support an answer; mapping
  uses native all-eligible inspection while retaining source/profile restrictions.
- A later name check found three wrong partial-name answers (abbreviation and
  initial boundaries). Their original outputs remain in name-boundary-first.json.
  Five negative variants were tested; conventional abbreviations, initials and
  lower-case/digit continuations now withhold as incomplete. This finite guard
  is not general English name understanding.
- The first full suite recorded four failures and 11 errors: one mapping failure
  plus loopback HTTP failures under denied socket access. A separate run with
  network permission passed 2,031 tests with two skips before the final name guard.
  The final stable source passed 2,032 tests with two skips in 432.313 seconds.
- The first frozen benchmark harness had a case-sensitive filename lookup error.
  The retained continuation fixes only that harness lookup and the status namespace;
  it does not replace original cases, oracle, source status or first outputs.

## Original four-gate diagnostic

The original frozen corpus, query/oracle bytes, adapter and first outputs are in
original-blackbox-evidence.zip (SHA-256
`f51b6796e9b04eb7944fbe29e3e26dba0f1c1bd02ba18897d21d7e1e792d2d44`).
The final replay keeps the same corpus, oracle and harness. All four provenance
cases pass, including the long paragraph. Native pinned supersession passes.
Both permission-denial cases and all three interruption/readback cases pass.

The remaining g2-natural oracle demands that ingesting a separately current
newer cancellation document automatically retire an earlier source. The supplied
bytes contain no exact predecessor pin or issuer/permission declaration. The
reader withholds; it does not rewrite old status. A later date and cancellation
prose cannot be promoted to an authorized retirement to manufacture an 11/11.
The frozen FAIL remains a FAIL. The proposed public benchmark invitation is held.

This is an authored same-operator interface diagnostic using subprocesses and
mock target files. It is not an independent evaluator, attested air gap, arbitrary
vendor endpoint or qualified general Switch Test/API. Raw target readback and
first errors are retained; ephemeral credentials/databases are not published.

## Time and continuity controls

Existing temporal controls passed 46 tests. A stale Chronos index withheld
history, producing one failure and six errors among its 12 acceptance tests.
A separate refreshed snapshot passed all 12. Seven declared correction-window
and date-role probes passed. Revision lineage, decision date, effective date,
request time and role-token validity remain different facts.

## Catalog and release boundary

Mitchell requested three distinct Nabu spaces after ship: Arachne (source-to-
question mapper), Switch Test/API (frozen tests and independent state readback),
and Calendar Calculator (native source-bound date arithmetic). The repository's
NABU_SHIP_QUEUE.json retains that condition. No candidate entry is advertised as
shipped here. Calendar Calculator is not the separate scientific calculator.

All earlier holds and frozen studies remain unchanged. No held Wampus inputs,
#241 packets, #182 restart, Journey 10 or Asclepius Turns 12–14 were run.

## Reproduce

From the candidate source, run:

```sh
python -m unittest tests.test_arachne tests.test_arachne_boundaries -v
python -m unittest discover -s tests -q
python tools/check_mcp_client.py --output NEW_SDK_RECEIPT.json
```

The SDK check requires the optional official mcp==1.26.0 package. Local HTTP
controls need loopback socket access. The original diagnostic ZIP contains its
freeze verification and replay tool; final-blackbox retains the unchanged test
inputs and separate final candidate source inventory. Source snapshots and
TESTED-SOURCE.json identify measured runtime bytes without a circular commit pin.
