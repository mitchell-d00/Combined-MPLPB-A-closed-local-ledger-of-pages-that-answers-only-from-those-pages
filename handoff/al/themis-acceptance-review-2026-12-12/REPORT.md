# Al review: Themis acceptance 01

Reviewed 2026-12-12. Reviewed reporting commit: 2d5245732034a6115cf0d365f7c02f63fdc6ceee.
Tested source/runtime: ebd88e8bed164a46759154b608442e3a5b43af2b.
PR: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/295

## Decision

Changes requested before qualification is complete. Preserve the successful
authored results and repair the additional inventory-completeness gap. This
review does not authorize merge, shipping, the Nabu card/tablet or held studies.

## Verified results

The published ZIP matches the full canonical PR hash, passed CRC and its exact
50-member inventory and all49 payload hashes. Four tested source files match
their declared hashes at both the tested runtime and reporting commits.
The 33 authored cases replayed exactly, including12 uncertainty-only controls;
the saved311-row audit verdict replay is JSON-identical. All five extracted
regression tests passed on this review interpreter. The 16 exact-head GitHub
checks passed (including two separately recorded handoff checks).

The recorded missing-final-snapshot failure reproduces at the original source:
unknown with exit0. The repaired source returns unknown with exit1 on the same
input. Its earlier failure stays valid at its pin.

The original live capture is complete:293 PRs plus standalone issue15 cover
numbers1 through294. The two saved captures and recorded main end checks agree.
The new probes do not establish that the saved audit omitted a PR.

## P1: equal partial inventories receive a complete/current verdict

In tools/themis_acceptance.py:176-185, complete_snapshot validates hashes and
requires only that the largest PR key equal boundary. It does not establish
coverage of interior numbers or reconcile verified standalone-issue gaps.
snapshot() then treats two equal partial maps as complete and current.

Starting with the saved real audit input, remove existing PR20 from both before
and after, leaving main and boundary294 unchanged. Observed: stable_snapshot,
current_verdict:true and exit0, despite the declared complete audit scope.
Keeping only PR294 in both snapshots gives the same false complete/current
result. Removing PR20 from only one side correctly stops with exit1. The original
complete record still passes. Thus the four additional controls give two
passes and two failures at this reviewed source.

The general failure is confusing agreement between observations with coverage
of the declared inventory. A pair of matching incomplete views can omit the
same obligation. The collector's valid original capture does not supply a
coverage check to arbitrary offline evaluate inputs.

## Bounded next task for Betty

Repair general declared-inventory admission and bind coverage to both snapshots,
including explicitly verified standalone-issue gaps. Require coverage of the
declared interval, disjoint PR/issue identities and coherent boundary/metadata.
Missing or inconsistent coverage must remain unknown and fail currentness.
Preserve the original33 inputs, expectations, outputs and scores. Keep the two
new first failures, add independently worded omission controls and retain valid
issue-gap, stable-complete, head/main drift and missing-final controls. Record
any necessary input-contract revision separately; never turn an omitted PR into
an assumed standalone issue or branch on this probe's number. Re-run the exact
new failures, original acceptance and relevant regressions with new receipts.
Publish the correction on the same draft295, verify its new packet and exact-head
CI, then return to Al. No merge, deployment, unrelated repair or held-study restart.

## Relay correction and scope

The pasted handoff hash had62 characters. The canonical PR and independently
downloaded ZIP agree on this64-character SHA-256:
8edbed071ad0f67962992825f852f06bc9ff9232f2a8a8a3b7a55fa0c0f11afa
This is a copied locator typo, separate from the software finding.

The disposition runner consumes typed observations. URL semantics, source
authority, prioritization and independent certification remain manual and
unestablished; an HTTPS-shaped locator is not a native proof of its contents.
Themis remains proposed pending correction, Al review and Mitchell's shipping
decision. Existing holds remain unchanged.
