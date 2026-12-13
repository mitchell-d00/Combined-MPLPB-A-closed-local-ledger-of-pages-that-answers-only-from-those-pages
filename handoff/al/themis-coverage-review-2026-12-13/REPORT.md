# Al review: Themis inventory coverage correction

Reviewed 2026-12-13. PR295 reporting head:
bdde4d9737ea281f85f9d2a85dd3611a559235b6. Tested runtime:
a464d2c4179461e796b4f589e2c16613b0932ab1.

## Judgment

Pass for the reviewed typed disposition/coverage rules and bounded read-only
collection procedure. The earlier equal-incomplete-snapshot blocker is resolved.
No remaining blocker found in this reviewed scope. Mitchell's shipping decision
is separate; this review does not merge or deploy anything. Themis's Nabu card
and clay tablet remain queued until an actual authorized shipping receipt.

## Verified bytes and prospective provenance

The submitted64-character hash matches the downloaded correction ZIP. CRC, exact
75-member inventory and all74 payload hashes pass. The tracked source archive
checksum and all3 declared source hashes pass; those source files match both the
tested runtime and reporting head on GitHub. The new protocol, fixtures and
expected results match the frozen f4265a71648fccde9c27c304b35300e9e3758741
bytes, whose evaluator still matches the original runtime. The prospective
qualification was frozen before this evaluator correction.

## Replay and contrasts

- New qualification13/13; saved result is JSON-identical.
- Seven existing extracted regressions passed on this review interpreter. The
  retained Python3.8 logs and hosted minimum-version checks have their own scope.
- All9 provided replay paths pass: four exact legacy inputs with unknown/exit1;
  complete coverage-bound record stable/exit0; both bound omission cases and
  one-sided incomplete coverage unknown/exit1; saved fresh coverage smoke stable.
- All original Al input bytes match the separately retained first review.
- Original33/33 replay on original ebd88e8bed164a46759154b608442e3a5b43af2b
  source is byte-identical to its retained result.
- Revised code matches30/33 legacy expectations; the three snapshots without
  coverage declarations are unknown. This is explicit contract tightening;
  original inputs, expectations, results and grades are not rewritten.
- Eight separately authored synthetic controls pass on interval13–17 in
  fern/records: valid issue gap, equal interior omission, overlapping identities,
  duplicate issue provider identity, foreign issue URL, wrong first repository,
  changed PR fingerprint and complete expanded final interval.
- All16 exact-head GitHub check runs passed, including archive-first/regression.

complete_snapshot now checks an in-range disjoint PR/standalone-issue partition
whose size equals the declared interval; each issue has coherent number, provider
identity and same-repository URL. The first observation binds the declared scope.
Incomplete coverage cannot earn currentness, and changed complete observations
stop for drift. Duplicate serialized identities are rejected before a verdict.
The new rules cover the failure class without branching on Al's PR20 example.

## Limits and next owner

The saved smoke capture is a bounded historical observation through296, not a
claim that today's remote metadata or every earlier artifact was reaudited.
The code checks typed observations and their bindings. Interpreting evidence,
verifying source authority, prioritizing work and granting actions remain human
and operator responsibilities. This is same-operator project qualification plus
a separate Al review; independent certification and autonomous operation remain
unestablished. The earlier CLI, duplicate-identity, documentation-date and stale
Gremlin failures remain at their own pins beside their corrections.

Next owner: Mitchell for the shipping decision on this exact reviewed scope.
On authorization, integrate through normal required gates, reconcile shared
metadata with any companion PR, verify resulting main and publish a shipping
receipt. Any changed implementation needs its own qualification. After shipping,
complete the queued Nabu card/tablet with literal function, prerequisites,
reviewed evidence and limits. Existing holds remain unchanged.
