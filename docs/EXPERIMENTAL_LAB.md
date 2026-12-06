# Experimental Lab

Last reviewed: 2026-12-06.

For an AI review of Combined MPLPB / Nabu, [inspect the full system through all four paths](SYSTEM_REVIEW.md) and report exact evidence, coverage gaps and scoped findings.

[MPLPB](MPLPB.md) · [Testing apparatus and evidence](TESTING_APPARATUS.md)
· [Component map](COMPONENT_MAP.md) · [Test Index](TEST_INDEX.md)

This area holds proposed capabilities, reader experiments, candidate repairs
and research. Use the [MPLPB guide](MPLPB.md) for the released user path.
An experiment's success establishes its measured cases, not general reading
ability. A branch candidate is not released merely because its report exists.

Scope: proposed or tested experimental capabilities. Use each pinned report's
revision and [the current handoff](../HANDOFF.md) to continue work; the
[history index](DEVELOPMENT_HISTORY.md) distinguishes earlier contracts.

[Project dependencies and packaging boundaries](RESPONSIBILITY_BOUNDARIES.md) maps the tools shared with the released product.

## Shipped modular components

Nabu is the public hub for shipped modular components. Choose a cast role,
tool, game or method and adopt as much or as little as needed, with each
component’s documented prerequisites. Combined MPLPB demonstrates the full
system being used to build and maintain MPLPB under human direction.
Names and illustrations are memory aids; every named entry is paired with
its literal function. [User Comfort Map and engineering choices](USER_COMFORT_MAP.md).


The lab's central engineering idea is to **make a claimed outcome answerable to
retained evidence, and preserve the mismatch when they disagree**. Its
[research goals](RESEARCH_OVERVIEW.md#research-goals) turn that principle into
traceable outcomes, visible disagreements, checkable continuation and bounded
repair tests. Retaining a setup blocker does not turn an unrun test into a pass.

## Concrete continuation example — the unfinished receipt audit

This is a retained continuation example inside the full Combined MPLPB
research environment. In the [#196 matched-handoff study](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/336272229a3a359d9a0a664eb02bbda204f5e9a0/evaluation/archival-inspection/handoff-matched/RESULTS.md),
the LangGraph SQLite memory arm recovered and verified the current decision,
superseded decision and open task, then stopped before producing the audit file.
The first result stays unchanged at
`336272229a3a359d9a0a664eb02bbda204f5e9a0`.

The [untouched first return](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/336272229a3a359d9a0a664eb02bbda204f5e9a0/evaluation/archival-inspection/handoff-matched/evidence/memory/first-return.json)
records three successful reads, then `finish` with `audit` as its argument.
That is not an `audit` operation. The final response names
`receipt-audit.json` and supplies counts, while `audit_readback` is null.
The [runner’s dispatch and readback](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/336272229a3a359d9a0a664eb02bbda204f5e9a0/evaluation/archival-inspection/handoff-matched/run.py#L161-L179)
invoke the audit separately and read the expected file only if it exists.
Thus the missing deliverable is observable against the frozen task, rather
than inferred from a prior conversation.

| What carried forward | What the retained record shows |
| --- | --- |
| Decision and evidence | Exact current, historical and task records, with source revisions and verified read receipts. |
| Open task | Audit the pinned receipt bytes, return `receipt-audit.json`, and keep publication on hold. |
| Actual work | Three verified record reads; no audit dispatch; no file at readback. |
| First stopping point | `finish(arg="audit")` ended navigation without invoking the audit. |
| Next test | The pinned report proposes a separately frozen interface preflight; later host-gate studies keep their own criteria and grades. |

Another session or person can open the handoff, follow it to that revision,
inspect the recovered records against the original evidence, and determine
where the process held and where it broke. The [frozen protocol](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/336272229a3a359d9a0a664eb02bbda204f5e9a0/evaluation/archival-inspection/handoff-matched/PROTOCOL.md)
keeps exact evidence, equivalent findings and the actual deliverable separate.
The [M note](../handoff/M_CONTINUITY.md) states Mitchell’s continuity claim;
[Clio](clio/README.md#continuity-miss) links the retained miss to subsequent
tests without replacing it with a retold summary.

This is ordinary use of the full environment: the closed local ledger is
surrounded by a continuation layer that preserves the first result, trace,
open task and authorized next step for inspection. Where a step requires
enforcement, the check belongs in code and the outcome needs separate
readback. This entry records an actual retained case; it runs no new model
attempt and leaves every original score at its own pin.

## Find a proposal or experiment

- [Cryptid programme and current work](../evaluation/cryptid/README.md): frozen
  mechanisms, candidate repairs, retained failures and transfer limits.
- [Bunyip](../evaluation/cryptid/bunyip/README.md) tests how wording and attribution
  affect supported answers.
- [Workflow authority and Git effects](TEST_INDEX.md#workflow-authority-and-git-effects)
  links the local effect studies. Apollo verifies a receipt producer's signature.
  Ares checks when a grant revocation takes effect across processes.
  [What each check establishes](RESPONSIBILITY_BOUNDARIES.md#what-each-check-establishes)
- [Scoped evidence extensions](SCOPED_EVIDENCE_EXTENSIONS.md): implemented paths
  and their bounded claims.
- [Intake and Research](departments/intake-research.md): source mapping, sorter
  proposals and candidate relationships; these are not automatically facts.
- [Research and development history](DEVELOPMENT_HISTORY.md): earlier proposals,
  implementations and the evidence that distinguishes them.

## How a repair becomes usable

Reproduce a failure on the current reader, freeze contrasting examples, retain
the baseline, and repair the common operation. Preserve existing valid support,
qualifications, source state and citations. Freeze the candidate before opening
fresh transfer material. Once transfer failures guide a repair, that material is
development evidence. Same-operator testing is labelled accordingly.

Required software checks and the normal protected release workflow still apply.
Detailed pins, scores, custody and unresolved misses remain in linked technical
reports and the [handoff](../HANDOFF.md). The [Test Index](TEST_INDEX.md) is the
authoritative inventory; this page does not maintain a second scorecard.

Reader owns verification rules, Intake and Research owns source proposals, and
Applications owns experimental interfaces. Their [department pages](departments/README.md)
retain commands and implementation paths. No physical file migration is part of
this navigation change.
