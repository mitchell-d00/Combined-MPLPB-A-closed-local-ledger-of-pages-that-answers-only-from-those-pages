# M note — Checkable continuity across sessions

Last reviewed: 2026-12-31.

Mitchell D. McPhetridge supplied the following statement and directed Al to
record it explicitly as an M note. His wording is preserved verbatim.

## Mitchell’s statement

> I’m building a way for work to continue across sessions where someone else can check what carried forward, what was lost, and what actually got done.
>
> A handoff records the decision, the evidence behind it, and the task still open. A new session can follow the record back to the exact revision. Where a step needs enforcement, I put a check in the code and verify the outcome separately. If the task was to produce an audit file, someone can inspect the file and check its contents against the original evidence.
>
> That distinction showed up in a real test. One session recovered and verified all three records, then ended without running the audit. The trace showed exactly where it stopped. We kept that first result and used it to design the next test.
>
> That’s the kind of continuity I’m claiming. Someone can pick up the work, inspect the rules and the evidence, and see exactly where the process held or broke.

## Link the claim to the retained record

### Milestone recognition and switches

Mitchell directed the case to be mapped as discrete switches and asked whether
it is a milestone. Al agreed to the scope **engineering/workflow milestone in
checkable continuation**: recovered records ON; audit OFF; expected file ABSENT;
first result RETAINED; follow-up design and authorization RECORDED. The
[switch map](../docs/clio/continuation-switches.json) and
[project-event supplement](../docs/clio/chronos-events.json) preserve evidence,
components, open work and date roles. They make an absence inspectable alongside
a presence. The map does not turn recorded authorization into a new grant.

The example is the memory arm in [draft #196 at its original pin](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/336272229a3a359d9a0a664eb02bbda204f5e9a0/evaluation/archival-inspection/handoff-matched/RESULTS.md).
It verified all three records, then called `finish` with `audit` as its argument.
No arm ran the audit or produced the required deliverable. This preserved
result distinguishes evidence recovery from action and accurate completion.

[Clio](../docs/clio/README.md) places later admission, reporting, request-binding
and evidence-state experiments beside the miss. Their results keep their own
frozen criteria and revisions. They do not change #196’s first grade.

[The full Combined MPLPB environment](../docs/COMBINED_MPLPB.md) explains the
ledger, laboratory, maps, timelines, work coordination and handoffs. Imp,
Chronos, Gremlin and Clio offer different views for recovering and checking
continuation. A received report, an independently read artifact and a verified
completion receipt remain distinguishable. This note records Mitchell’s claim
and the evidence route; it grants no new experiment, effect or release.

[M’s direct Betty handoffs](M_OUTSIDE_BETTY_TURNS.md) records the Turn 8 successor and Turn 9 prompt prepared with Outside
while Al was occupied.

## Artifact-carried public continuity

**Maintainer clarification recorded 2026-12-31.** The continuity claim concerns
an engineered public semantic substrate: a stateless AI or human, using public
search and browsing, can attempt to reconstruct the program's structure,
history, current constrained state and revision discipline without a prior
private session or model memory. **The artifacts carry continuity; this is not
a claim that the AI remembers.**

Mitchell supplied the following definition for the public claim:

> Multi-Platform Linked Public Building for Stateless AI Continuity is the deliberate construction of a publicly recoverable, semantically stable, constraint-bearing research architecture—composed of complete artifacts, bidirectional navigation loops, timestamped revision history, and explicit guardrails—whose purpose is to enable stateless AI systems with web access to reconstruct and continue the work from any internet-connected interface while preserving continuous vulnerability to revision and empirical test.

The required elements are:

1. Complete artifacts declaring identity, scope, status, hash, parent and depth.
2. Bidirectional navigation loops linking an entry back to relevant constraints
   and history.
3. Timestamped revisions with explicit supersession, retirement and lineage.
4. Explicit guardrails: eligibility rules, conflict halts, absence statements
   and scope boundaries that reconstruction must respect.

A fresh search/browse-only reconstruction should recover stable terminology and
operator meanings across formats/models, documented failures and retractions,
and the distinction between operational constraints, heuristics, metaphor and
physics. A specified attempt can succeed or fail. Recoverability does not
establish final truth of the contents or guarantee that every model/interface
will succeed. It keeps the current constrained state recoverable, revisable and
open to empirical test.

Combined MPLPB is the local executable counterpart: the closed ledger and its
bounded reader use current eligible records, conflict halts and absence behavior
under their declared contracts. The broader public-web recovery claim and a
particular local reader guarantee retain separate scopes and evidence. Re-entry
is from pinned files, not accumulated private chat context.

The earlier #196 miss above retains its original result: recovering records was
not running the audit or producing the required file. This clarification neither
regrades that result nor reports a new controlled fresh-agent experiment.
Repository links, CI, same-session recovery and implementation activity do not,
by themselves, establish search-only stateless continuity. Any new claim of that
kind needs its own frozen entry conditions, allowed access, success criteria,
retained first response/trace, source pins, failures and unresolved work.

[TeamBuilding's application](../docs/TEAMBUILDING.md#artifact-carried-continuity-and-re-entry)
and [M's recursive-decomposition note](M_RECURSIVE_DECOMPOSITION.md) connect this
clarification to the working procedure. Each note remains a record of direction
and method, not an independent grant of experimental or write authority.
