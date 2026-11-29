# Al note 0035 — Editorial question transfer diagnosis

Last reviewed: 2026-11-29.

Mitchell wants to find out why independently worded editorial questions
still stop. [#154] shipped at `824d28ce71aafeb69abed1d615cb6081c7aaf365`.
Its original three answers and nine withholds retain their first grades.
The live reader reproduced the known three-citation answer and withhold
after withdrawal. In the separately authored [#155] packet at
`021f0d21a0cc0b6f45bb9ddc4589cf4ffb58d63b`, both readers reached
`interpretation_unsupported` on all five questions. Neither checked
editorial attribution or a target in that run. Keep the first outputs,
score and key in their approved custody.

The [shipped route] uses three full-string request forms. Its source
checks require one numbered source, an explicit editorial pointer, one
eligible same-edition target, three exact citations and a final
source-state recheck. A grammar stop alone does not identify which
meaning components were missed or whether these sources satisfy that
proof contract. Diagnose both before expanding the question parser.

## One sprint for Betty

1. **Replay the consumed misses.** In approved custody, use #155's five
   cases as diagnostic evidence. For each, record the requested relation,
   editor or author role, direction, source identifier or scope, and any
   restriction or extra obligation. Inspect where the released matcher
   stops. For each positive that can be expressed in the shipped grammar
   without dropping meaning, record and pin a meaning-preserving wording
   pair before running it. Keep the corpus, profile, ranking and budgets
   fixed. Run the alternate wording separately and record recognition,
   source, editorial pointer, target, admissions and final-state stages.
   If a faithful rewrite cannot be made, state the remaining obligation.
   Report whether the canonical replay reaches exact native support.
2. **Develop one rule if the trace supports it.** Choose one recurring
   question-construction failure. Capture the complete requested relation,
   explicit editorial attribution and a unique referring document scope.
   Reuse the repository's [whole-question binding] approach where it fits.
   Preserve direction, qualifiers, polarity and remaining obligations.
   A binding can invoke the existing verifier. It carries no evidence
   authority. Keep the native witness checks, eligibility and final
   source-state check, ranking and budgets fixed. Leave questions with
   unresolved roles, scope or extra conditions unresolved. Avoid exact
   fixture strings, source-specific aliases, and question rewrites that
   silently drop constraints. If the canonical probe exposes another
   proof blocker, stop at that stage with its trace.
3. **Freeze tests prospectively.** Before any implementation, pin the
   baseline, independently worded development contrasts, stage and
   citation expectations, scorer, budgets and a separate fresh packet.
   Include positives with the same intended relation and different
   wording, an author reference, reversed direction, an ambiguous
   source, compound or negated requests, and missing, withdrawn or
   duplicate targets. Keep the held examples and reference spans away
   from the implementer until the candidate is pinned. Use an unexposed
   reviewer where available and label the actual exposure. Keep the
   original #155 grades. Any case that informed the change is consumed.
4. **Measure and stop.** Require exact editorial attribution and citations
   on each declared positive, the stated control stops, zero unsupported
   claims and zero new execution failures. Report recognition, native
   proof and checked claims separately. Preserve #154's three original
   positives and nine controls and the released response, subject and
   withdrawal rules. Archive and verify candidate bytes before first
   fresh execution. Preserve first raw outcomes, hashes, changed stages
   and the exact resume command. Stop after one demonstrated rule or an
   exact blocker. Use a separate reader PR and keep production dispatch
   inactive.

[#154]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/154
[#155]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/021f0d21a0cc0b6f45bb9ddc4589cf4ffb58d63b/evaluation/archival-inspection/editorial-transfer-01/BETTY_NOTE.md
[shipped route]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/824d28ce71aafeb69abed1d615cb6081c7aaf365/mplpb_answers/documentary_editorial_pointer.py
[whole-question binding]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/824d28ce71aafeb69abed1d615cb6081c7aaf365/mplpb_answers/ordinary_questions.py
