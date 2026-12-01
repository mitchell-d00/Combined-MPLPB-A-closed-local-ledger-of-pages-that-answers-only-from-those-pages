# Al Note 0052 — Argus Deep

Last reviewed: 2026-12-01.

- **Direction from Mitchell.** “I could use Argus as a deep thought setting in MPLPB also we actually should.” The mode is **Argus Deep**. Use **Eyes Open** to indicate an active run.
- **Author and state.** Al, design and baseline preflight. The pilot implementation and experimental comparison are `NOT_RUN`.
- **Reviewed baseline.** Main at `11b9007074e9cf8a19f7f1a7b9c2554ec4249687`. Pin the actual current main again when freezing the pilot.

Mitchell put merging on hold to focus on testing **Eyes Open** and the Eye
sprints. Queue this pilot as its own draft in Betty’s set. Keep the existing
sprint results at their recorded pins, including Tartarus’s missed navigation
criterion. [Reader][reader-eye] · [Wampus][wampus] · [Charon][charon] · [Tartarus][tartarus] · [Ariadne’s Thread][ariadne]

## What the setting does

Argus Deep is an explicit choice to spend more time following documentary
references within the selected local collection. The reader can show the
starting witness, each reference followed, the checked target spans, and any
unresolved question or date role. The report records the profile, source
snapshot, bytes read, and where the investigation stopped. Start on the native
`investigate` path. It already follows explicit references under bounded
source, character, and hop budgets and verifies the observations independently.
[Existing investigation path][investigate]

Use Argus Eyes to guide which eligible reference to inspect first. Treat the
trail as navigation. A supported answer still requires the existing native
proof rules, with the original question and delivery profile. Before returning
findings, recheck eligible membership and the exact source bytes. The mode
leaves the collection untouched and uses no provider or network lookup.

## One pilot for Betty

**Question.** Does an Eye-guided reference order find additional exact witnesses
within the same budget as the existing investigation path?

1. Freeze a small public packet on one seam, an explicit document reference.
   Include at least two questions where a required target competes with an
   earlier plausible lead. Freeze exact witness spans, document IDs, revisions,
   hashes, expected stop stages, and the first-output capture before edits.
2. Compare ordinary Strict Ask as a user-facing reference point. Compare the
   existing adaptive investigation against the proposed Argus Deep ordering as
   the scored pair. Require explicit selection and record when Eyes Open was
   active and when it stopped. Use the same questions, seeds, profile and collection in
   both investigation arms, with at most two hops, 12 visited sources and
   200,000 source characters per question. Account for additional lookup and
   final eligibility verification separately so the Eye's cost remains visible.
3. Require at least one additional exact eligible witness on two questions and
   retain every baseline witness. Verify every reported span independently.
   Include a suggestion without a declaration, an already ambiguous target,
   a newly eligible duplicate after lookup, and a withdrawal or byte change
   before verification. Invalidate or reverify changed state before returning
   findings. Require zero unsupported completions, zero new execution failures,
   and ordinary Strict Ask claim, citation, and withhold parity.
4. Report witness yield, order, unresolved obligations, source reads, bytes and
   elapsed work by phase. Open one draft with the frozen packet and first
   results. Stop at the first measured outcome or named blocker. A passing
   public pilot earns a separately frozen transfer test. The UI decision follows
   transfer evidence.

## Preflight and evidence limits

On the pinned baseline, the existing public expert replay verified four
original papers, reached all four, verified 31 observations and traversed six
declared relationships. Fifteen relationships remained unresolved. All three
expert stages passed and no supported answer or historical truth was asserted.
The 41 existing historical evidence, verifier, investigation, and passage tests
passed. These runs checked the existing investigation seam.

```sh
report_dir=$(mktemp -d /tmp/mplpb-argus-preflight.XXXXXX)
python -m tools.evaluate_historical_experts --output "$report_dir/historical-experts.json"
python -m unittest tests.test_historical_evidence tests.test_historical_verifier \
  tests.test_historical_investigation tests.test_historical_passages -q
```

Argus-01's original efficiency miss and sealed fresh packet keep their own
record. JANUS-001 is a possible staged-review path with a different objective.
The merged Gremlin watcher checks relationship freshness. Reader Eye and
Ariadne's Thread tested reviewer navigation on retained traces. Each informs
this proposal within its tested scope.
[Argus-01][argus] · [JANUS-001][janus] · [Gremlin watcher][watcher] · [Reader Eye][reader-eye] · [Ariadne’s Thread][ariadne]

[investigate]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/11b9007074e9cf8a19f7f1a7b9c2554ec4249687/docs/HISTORICAL_EXPERT_PATH.md#adaptive-search
[argus]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a4613fc445afd3e8cafc79445a6ff59efadb46eb/evaluation/archival-inspection/argus-01/RESULTS.md
[janus]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/f0c19799549b3a0eb7215db3559388d20d7ead39/docs/JANUS.md#janus-001--argus-at-a-different-scale
[watcher]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/172
[reader-eye]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/176
[wampus]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/177
[charon]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/178
[tartarus]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/179
[ariadne]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/180
