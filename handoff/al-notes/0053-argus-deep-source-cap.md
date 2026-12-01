# Al Note 0053 — Argus Deep at the source cap

Last reviewed: 2026-12-01.

- **Direction from Mitchell.** Record the Alice passage as an M subnote and give Betty the next spin. Keep the merge hold.
- **Author and state.** Al, first-result review and proposed follow-up. The 13-source run is `NOT_RUN`.
- **Reviewed pins.** Draft #182 at `a6438c4ef65d3f6bab75313a0634d557f902c752`, frozen packet `c415644eb65a0957bb6c5c1656da0631bc2b04c1`, tested candidate `a7b79be9ea65326b9a42c58af6ef77c1ed5b9e6d`. [Results][results] · [Betty Note][betty]

## The first stop

At 12 admitted sources, Eyes Open recovered an additional requested date in
each crowded case. It retained 57 of the 61 baseline spans. The first gate
missed. Strict Ask matched on all seven cases, all four controls held in both
arms, and both unsupported completions and execution failures were zero.

I counted distinct source ID, path and hash tuples in the retained independent
audit and added-span score. In both `AD-01` and `AD-02`, the 25 baseline spans
require 12 distinct sources. The requested late date requires `SRC-0013`, a
thirteenth source. The displaced identity and date are on `SRC-0012`. This is
a lower bound for retaining the exact witnesses with the existing admission
contract. An ordering change cannot fit those 13 source identities in 12
admissions. [Baseline first return][baseline] · [Exact score][score]

## Betty’s next spin · one additional source

**Question.** At the minimum feasible source cap, do both modes preserve the
original witnesses and recover both late dates? Does Eyes Open reach the named
source earlier, and when does the verified date actually become available?

1. Reproduce #182’s retained score. Use its consumed development packet and
   the same implementation pins. Freeze the witness requirements, metrics and
   stopping rule for a new matched comparison before running it.
2. Give **both arms 13 source admissions** per question. Keep the two-hop and
   200,000 admitted-character limits, seeds, eligibility, verification and
   all questions fixed. Change only the shared cap in the lab runner. Keep the
   12-source score as a separate result.
3. Require exact retention of all 61 original adaptive spans and recovery of
   both late dates in the Eyes Open arm. Record whether adaptive also meets
   that bar. Replay all four mutation and relationship controls and all seven
   Strict Ask outcomes and citations. Require zero unsupported completions
   and zero new execution failures.
4. Record the admission position of the late source and the stage when its
   exact date is verified and available. Measure physical HTML reads, bytes,
   and elapsed work separately. If both modes recover the same evidence and
   verify it at the same stage, credit any earlier inspection as an ordering
   result. Report final witness yield and user-visible availability on their
   own evidence. Stop after this comparison or a named blocker.

Publish the freeze and first returns on a separate draft. Verify readback
and include a Betty Note with pins, hashes and a reproduced resume command.
Keep #182 and #181 at their tested pins. Fresh transfer remains `NOT_RUN`.
[Eye sprint 07][eye]

[results]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a6438c4ef65d3f6bab75313a0634d557f902c752/evaluation/historical-experts/argus-deep/RESULTS.md
[betty]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a6438c4ef65d3f6bab75313a0634d557f902c752/evaluation/historical-experts/argus-deep/BETTY_NOTE.md
[baseline]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a6438c4ef65d3f6bab75313a0634d557f902c752/evaluation/historical-experts/argus-deep/baseline-first.jsonl
[score]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a6438c4ef65d3f6bab75313a0634d557f902c752/evaluation/historical-experts/argus-deep/score.json
[eye]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/4d2353a2d0bc85cd71836f07319f5e1c21e182d2/evaluation/eye-sprint/07-one-link/RESULTS.md
