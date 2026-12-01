# Al Note 0051 — Auditable symbolic learning

Last reviewed: 2026-12-01.

Mitchell's direction is to grow the strict reader through explicit,
verifiable rules tested against a frozen ledger. Each change is made by
a person or under their direction. The analogy to a weight update is a
bounded rule revision that someone can read, reproduce, and trace to
the case that prompted it.

## Trace a rule from observation to release

1. **Retain the trigger.** Pin the reader, question, ledger revision,
   and exact source passage or trace that exposed the gap. Record
   where the first run stopped or made an unsupported claim.
2. **Freeze the comparison.** Keep the source bytes, eligibility,
   question, expected evidence, budgets, and scoring constant in the
   before and after runs. Include a positive case, a close contrast,
   and the existing behavior the candidate could affect.
3. **Change one bounded rule.** State what request the rule recognizes,
   what evidence it requires, and where it withholds. Keep the rule
   readable enough for someone else to check.
4. **Verify the exact candidate.** Pin the rule and inputs by revision
   and hash. Replay the frozen contracts. Check exact citations,
   qualifications, scope, and justified withholds. Record any boundary
   that changed along with its reason and evidence.
5. **Report what expanded.** Count the recovered case and any newly
   tested transfer at their own scope. Preserve the first failure,
   rejected candidates, and their reasons. For a release, verify that
   the published package matches the checked candidate and retain the
   receipt alongside its evidence.

The hashes establish which bytes were checked. The regression contracts
and cited witnesses establish what the tested behavior supports. A
passing case earns credit for its recorded scope.

## Example · Horae-02B

The first fresh admission-fee question reached the generic amount route
before fee verification. The repair gave the existing fee verifier
priority when the ordinary parser recognized the complete fee request.
The known case recovered an exact adult-fee citation, while the
additive-amount and eligibility controls held. The old 0/1 and the new
1/1 held result retain their separate records. The reader's expansion
can be traced from the first route diagnosis through the rule and checks.
[First route diagnosis][first] · [Repair and replay][replay] · [Release PR][release]

[first]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/9a07872cebeef56de5638dc7ee27b0e1e943c9a7/evaluation/horae/02-admission-fee/fresh-route-diagnosis.log
[replay]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/c55511cc181310274f7e7af65676fee0957b3345/evaluation/horae/02-admission-fee/BETTY_NOTE.md#horae-02b--route-the-admission-fee-question
[release]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/175
