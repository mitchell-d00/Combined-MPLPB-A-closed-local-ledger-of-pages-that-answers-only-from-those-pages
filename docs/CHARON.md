# Charon — Orient a new session / recover role and working state

Last reviewed: 2026-12-06.

For an AI review of Combined MPLPB / Nabu, [inspect the full system through all four paths](SYSTEM_REVIEW.md) and report exact evidence, coverage gaps and scoped findings.

Start here with a repository link and the role or task M gave you. M is the user
who directs the work and decides what proceeds. “Help me use Charon” opens
navigation help in your current assistant. This guide and the [public manifest]
are readable records. They grant no access and launch no agent or work.

## Recover the work

1. **Purpose and permissions.** Read the [project README] for purpose and the
   [role rules] for the requested role. Use the [working-method note] when the task depends on M's earlier direction. Check the visibility rule before reading
   coordination. If you have a blind assignment, use only its approved packet
   and neutral view. If you lack browsing or the required read or write
   capability, name the specific blocker and what you could check.
2. **Select the assignment.** Start with the explicit public task, Note, or PR
   the user supplied, even when another PR is newer. With competing plausible
   tracks and no selection, list their purposes and owners, leave selection
   open, and take no action on either. Use the [Al Notes] and [open work]
   register for context. Open roles can consult the [public Hangout] and [Imp]
   for pointers to receipts. A ticker entry records a publication or observation.
3. **Verify the working state.** Read the applicable first or latest applied
   report and its exact commit, file or archive pin. Compare the report's
   recorded head with the active PR head. If they differ, inspect what changed,
   label the earlier evidence with its original pin, and state any unresolved
   drift. Keep the report's observation time, GitHub check time, and release
   status separate. The [main handoff] gives product context.
4. **Return the decision record.** Report your requested role and task, source
   pins, what ran or was applied, the retained evidence and what it establishes,
   blockers or gaps, and the next owner or decision. Cite the original record
   reached through [Gremlin], [Chronos], or the [test index] as needed.

## Read and return by role

| Requested role | Read and return |
| --- | --- |
| Al | Check the original report and archived evidence at their pins. Return reviewed findings, a bounded next test or a blocker to M. |
| Betty | Check M's scope, the exact assignment and active working pin. Execute only what is authorized. Retain the first result and return its evidence and next owner. |
| Outside | Check M's review question, source revision and visibility boundary. Return bounded observations with uncertainty. M decides what to relay. |

A **segment** is one bounded part of a turn. A **turn** is the assigned role's
work and return. A **round** returns to M for a decision. BOA is **Betty →
Outside → Al**, directed by M. Charon helps recover the role and its next step
under those boundaries.

## Public example — verify the retained #247 disposition

Choose [PR #247’s review receipt] as the explicit task record. Read its work
status and compare its recorded review head with GitHub's current PR head.
The receipt pins a review ZIP at
`74f9d084ee1d45c8443315ef690cf7c4c31580f4`. With HTTPS, curl, sha256sum and
Python 3 available, run the following from a disposable directory.

```sh
curl -fsSL --max-time 30 'https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/74f9d084ee1d45c8443315ef690cf7c4c31580f4/handoff/al-notes/reviews/0078-closeout-r2-review.zip' -o charon-example.zip
printf '%s  %s\n' '8938bcdfd6c7742d43dc8cfdef8923d46abbb21f1de1fe9c32c5cbd3eb279a82' 'charon-example.zip' | sha256sum -c -
python3 -m zipfile -t charon-example.zip
python3 -m zipfile -l charon-example.zip
```

After the digest and CRC match, inspect `AL-CLOSEOUT-REVIEW.json` and
`SOURCE-REVIEW.json` in the ZIP. The review carries 9R through 11 as retained
first results and records 12–14 as `NOT_RUN`, blocked at the consumer
prerequisite. This example exercises source discovery and artifact readback.
The saved study and its holds stay closed.

[project README]: ../README.md
[role rules]: TEAMBUILDING.md
[working-method note]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/67384909a78996b1713bd161b5898c816e08c237/handoff/al-notes/README.md#al-goals
[Al Notes]: ../handoff/al-notes/README.md
[open work]: OPEN_WORK.md
[public Hangout]: ../handoff/CHATGITTY_CAST_HANGOUT.md
[Imp]: imp/README.md
[main handoff]: ../HANDOFF.md
[Gremlin]: gremlin/README.md
[Chronos]: chronos/README.md
[test index]: TEST_INDEX.md
[public manifest]: ../.well-known/mplpb.json
[PR #247’s review receipt]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/247#issuecomment-7418732989
