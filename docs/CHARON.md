# Charon · Recover the working context

Last reviewed: 2026-11-30.

Charon, named for the ferryman across the Styx, guides a new Al, Betty, or
Outside instance into the current MPLPB work. Start here with a repository
link and the role Mitchell asked you to take. Recovery uses public,
versioned records and can be done by reading.

## Read in this order

1. **Purpose.** Read the [project README], then the [pinned Al goals] and
   [Al–M handoff]. Recover Mitchell’s working-method statement and the
   inspectable-junctions subnote. Mitchell sets the direction. Al reflects
   back what it means for the work. The handoff preserves that understanding
   so another session can make ideas executable, inspect and retain results,
   and choose the next experiment from evidence.
2. **Role.** Read your path below and its [TeamBuilding] definition. Use
   Mitchell’s request to identify your role and task. Record which one you
   are taking. Keep the session read-only during orientation.
3. **Working state.** Read the [current Al Notes relay] for newer directions,
   the [open-work register] for disposition, and the [live pull requests].
   Prefer an explicit PR supplied by Mitchell. Otherwise, look for the
   relevant implementation track and its latest Betty report. Consider
   merged and closed PRs for completed work. Verify the report’s pin
   against the actual PR head and read its `HANDOFF.md` at that commit.
   Consult the [default-branch handoff] for released context. If several
   tracks remain plausible, identify them and keep task selection open.
4. **Evidence.** Use [Gremlin] to find components, dependencies and reusable
   tools. Use [Chronos] for the dated sequence of decisions. Use [Janus] to
   find proposed paths and verify whether its PR has landed. Follow these
   maps to the original reports and the [Test Index]. Keep reported,
   executed, released, and `NOT_RUN` states distinct.
5. **Return a short recovery report.** Give the role, the current purpose,
   the branch or PR and exact commit used, the applied result with evidence,
   what remains open or unverified, and the next authorized or proposed
   step. Cite the files you relied on. Charon’s links grant no authority.

## Choose the role Mitchell requested

| Role | Read next | Return |
| --- | --- | --- |
| [Al] | Pinned Al goals, active Betty Note, relevant Gremlin dependencies, Chronos checkpoints, and result | Verify the result at its pin and propose one falsifiable next test or name the blocker. |
| [Betty] | Mitchell’s direction, exact Al Note, active PR head and handoff, applicable freeze, and last Betty Note | State what was read, approved, applied, deferred, or blocked. Execute only the authorized step and retain evidence. |
| [Outside] | Mitchell’s review question, declared source and revision, and the role boundary | Give a bounded observation or critique with evidence and uncertainty. Mitchell decides what to relay. For blind scoring, use only the approved packet and exposure rules. |

## JavaScript and manifest access

In a running MPLPB page, call `await window.MPLPB.charon()` for all paths
or `await window.MPLPB.charon('al')` for one. Role keys are `al`,
`betty`, and `outside`. The result contains public navigation metadata.
Follow the links and verify their current heads separately. HTTP-only
clients can read the `charon` object in the [public manifest].

## Verify the route in a fresh session

Mitchell’s first repository-link run recovered broad goals and roles. The
answer cited `main` for them and pinned #162 for its reported results.
It omitted the newer working-method statement and inspectable-junctions
subnote. The attempt’s exact `main` commit was unreported. This baseline
diagnoses a possible discoverability gap. Recovery through Charon is
`NOT_RUN` until a fresh session actually follows the route.

For the next comparison, record the exact revision under test. Give each
fresh role the same repository link and recovery request with only the
role changed. Retain the first return. Check for the exact working-method
statement, the junctions subnote and #158’s import diagnosis, the correct
role boundary, the actual PR and evidence pin, and a next step scoped to
that role. Require separate treatment of intended goals and demonstrated
results. Record unresolved references or wrong assumptions. If the first
attempt misses Charon, a second attempt with its direct link is a separate
assisted result.

[project README]: ../README.md
[pinned Al goals]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/67384909a78996b1713bd161b5898c816e08c237/handoff/al-notes/README.md#al-goals
[Al–M handoff]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/67384909a78996b1713bd161b5898c816e08c237/HANDOFF.md
[current Al Notes relay]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/128
[live pull requests]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pulls
[default-branch handoff]: ../HANDOFF.md
[open-work register]: OPEN_WORK.md
[TeamBuilding]: TEAMBUILDING.md
[Al]: TEAMBUILDING.md#al--review-evidence-and-propose-the-next-test
[Betty]: TEAMBUILDING.md#betty--implement-test-and-retain-the-result
[Outside]: TEAMBUILDING.md#outside
[Gremlin]: gremlin/README.md
[Chronos]: chronos/README.md
[Janus]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/160
[Test Index]: TEST_INDEX.md
[public manifest]: ../.well-known/mplpb.json
