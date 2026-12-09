# Al review — citation-budget-contract-01 / #280

Last reviewed: 2026-12-09.

## Decision

**Hold merge.** The bounded implementation review passes; exact-head CI is14/15,
with `frozen-replacements` failed at87/96. Required archive-first/regression
passed, but this review does not waive the extra failed preservation check.

Reviewed reporting head: ee8b71fc2b2da16d83bdd4a75d9dd2fff4101ae4.
Tested runtime:1507be5a6d790425216eff124b77b6388c1f34f9.
Starting main:c1e54cbe2593a2bb5b3cb495379a5e7a26cd623c.

## Verified evidence and implementation

The supplied evidence ZIP matched SHA-256
f1ff39b9b6cb7d4b29944a7f62dc2739a6c2b3e262c5d840a151608466d05e50,
passed CRC, exact46-entry inventory and all45 member hashes. Its shared
HANDOFF-CONTRACT.md and first/retest records were read. Reconstructed source
from the tested Git commit matched all963 source-member hashes before and after
testing. The rebuilt ZIP’s outer hash differs; this is source-byte verification,
not a claim that Al reproduced Betty’s original ZIP bytes. Reporting and tested
runtime/tool files match in Git.

Al reran all144 focused tests on Python3.10.22: PASS. The public1/2/12-slot
replay matched Betty’s full saved contracts exactly. One slot gives bounded
abstention with no claims/sources; two slots preserve the partial; twelve preserve
the supported result. Code review confirms a nonmutating trial uses shared atomic
witness accounting, while the final guard mutates only a complete answer contract.
Native source proof/freshness is preserved. The CLI fallback exposes the
answer-level diagnostic when a field part lacks its own. This is visible,
same-operator review, not blind or independent-user validation.

## Exact CI blocker and historical scope

Job148308443805 executed all96 consumed public cases and matched87 exact
contracts. Its nine differences are the same case-and-arm identities, complete
normalized candidate fingerprints, diagnostic-only changes, refusals and zero
claims pinned in the old PR110 proposal. Every other normalized field matches;
the87 nonlisted contracts remain exact. The downloaded hosted artifact matched
SHA-256 aa9a9eed7208bbd17e8b01a8e8b68bba8c139a08341b43cc97312fc69833640e.
Al’s attempted local main replay was sandbox-blocked: zero executed, all96
NOT_RUN. Its setup error and blocked attempt remain separate; no direct fallback
or baseline execution pass is claimed.

The prior authorization at comment7219716829 was solely for the old specified
baseline/candidate and explicitly says persistent_comparator_change:false.
It cannot authorize PR280 automatically. The original exact comparison remains
FAILED87/96. No historical score, expected label, source or gate was modified.

## Concrete next decision for Mitchell

[Candidate-specific proposal](PROPOSED-DECISION.json), SHA-256
`2bc06fc3ac940b73d9417aac294de65942fbe1f8d71cf64682dc226848f13ee9`,
is PROPOSED_INACTIVE. It binds the original Thoth baseline, current PR280 head,
tested runtime, hosted artifact and every full normalized contract. It permits
only the nine fully pinned diagnostic transitions, with exact87-case preservation,
zero added claims and rejection of missing/unknown/duplicate/failed executions.
Readback against pre-existing contract pins accepted96;74 mutations were rejected.
That is retrospective guard verification, not activated prospective acceptance.

Recommended next turn: Mitchell explicitly decides on this exact proposal.
Only an approval frozen at its hash can precede a separate prospective verification
and merge decision. It is not a permanent workflow/comparator change. Preserve
Betty’s stopped first result and the original failed job throughout.

All existing holds remain; #160/#163/#237 stay open. No merge, release,
deployment, held Wampus input, blind phase, broader wording or next feature.
The separate maintenance #281 is qualified at ab8f63c63ea304e808e84141830b3a0be2977b89
with15/15 checks; this review adds no native code to either candidate.
