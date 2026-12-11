# Al Notes: versioned repository relay

Last reviewed: 2026-12-11.

This is the canonical Al-note set for this repository. Mitchell authorized
repository notes to replace the manual copy-paste relay. The first example is
[0001: Gremlin and the repository relay](0001-gremlin-and-repository-relay.md).
[Note 0002](0002-first-live-relay-and-bastet-integration.md) records the first
reported successful live relay and the concurrent Bastet integration. The notes
are coordination records; they are not imported source-ledger facts.

## Roles and authority

Al normally reviews evidence and proposes bounded next work. Publishing an Al
note records advice without turning it into a Betty result or a maintainer
instruction. Implementation outside that normal Al role needs an explicit
maintainer override recorded with its scope. Note 0001 records Mitchell's
Gremlin override. This does not imply a permanent change of role or independent
review of Al's own implementation.

Mitchell's authorization is identified separately from advice, software output,
and the note's claimed role. An author or role label is not authentication.
Nothing reads this directory and automatically dispatches work, grants a
capability, changes release requirements, or merges a PR.

## Write and consume a note

Use a numbered Markdown file and the [template](TEMPLATE.md). Record the
reviewed base revision, evidence, recommendations, authorization scope,
implementation under any override, checks actually performed, limits and next
step. Link the note from the PR report. Do not edit a published historical note
to claim a later outcome; append a dated follow-up or a new numbered note.

Betty reads the note at its actual Git commit, then records in her own PR report
and handoff: note path, note commit, read status, what she applied, deferred or
rejected, resulting implementation commit, and checks or blockers. Reading and
applying are separate events. A non-implementation note can be acknowledged
without changing source. A note commit is an identity pin, not proof that its
recommendations are correct or authorized.

After compaction or a fresh session, recover the newest applied PR report and
handoff before following a note. A newer proposal does not supersede a checked
result by date alone. For concurrent Bastet and Gremlin work, preserve both
working-state records and reconcile deliberately.

## Visibility and custody

Only publish approved public coordination material here. Do not copy held keys,
restricted source text, private correspondence, or hidden scoring material.
An unlinked public file remains public. A fresh evaluation participant must
follow its frozen reading route; prior answers and scores in notes are exposure,
not fresh evidence. The note relay's effect on time, cost and correctness is
unmeasured until a separately designed evaluation runs.

`/workspace/AL-NOTES.md` may serve as a local pointer to this set. A local path
is not automatically present on another machine. Use the repository commit
and note path for the durable cross-session relay.

## Later Al advice

[Note 0003: next phase](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a36cc00a52d28588e22a1e0faa5e6451451976fa/handoff/al-notes/0003-next-phase-evidence-to-git-effects.md)
retains its original publication pin. [Note 0004](0004-heka-diagnostic-disposition.md)
addresses the held Heka-01 diagnostic differences; it records advice rather than
a new implementation or a changed score.

[Note 0005](0005-hermes-namespace-binding.md) proposes the specific Hermes-02
namespace-binding contrast omitted from the first Greek packet. It is advice;
no namespace-injection outcome is asserted before that experiment runs.

[Note 0006](0006-greek-trust-and-recovery-sprint.md) recommends keeping the
existing regression sets and extending Greek with Apollo, Ares and Hestia
provenance/revocation/recovery experiments. These are proposed lab tasks, not
new measured results.

## Current infrastructure relay

[Note 0072](0072-report-time-freshness-and-cast-plan.md) carries Mitchell's
three-disposition reporter sprint and Al's separate infrastructure authorization.
Its exact published pin and the reviewed working state remain in the note;
this link does not infer Betty's acknowledgment or a new result.

On reactivation, apply the role's visibility policy before opening
[ChatGitty Cast Hangout](../CHATGITTY_CAST_HANGOUT.md). Open roles recover the
public posts alongside the handoff. Eyes-closed roles use only an approved
neutral view or an observable skip, without loading the full board.

## Current recorded coordination — 2026-12-03

[Note 0073](0073-nine-turn-current-report-host-sprint.md) authorized the
original nine-turn host sprint, which stopped at #221's setup failure.
[Note 0074](0074-storage-recovered-host-sprint.md) authorized the recovered
baseline; #222 qualified and #223 then stopped on a native/proof codec
boundary failure. [Note 0075](0075-native-codec-boundary-and-host-continuation.md)
is the latest published assignment. Its acknowledgment is unobserved at this
projection; read the actual latest PR report before resuming.

[Imp](../IMP.md), the [cast plan](../CAST_PLAN.md) and
[ChatGitty](../CHATGITTY_CAST_HANGOUT.md) distinguish those states. Apply role
visibility before loading the board; no held material belongs here.
The canonical notes publication is pinned at
`ad12821a36d15836501f4c016f98ab4282844c20`. This main-based infrastructure
copy imports public coordination only, not Betty's lab code or experiments.

## Retained 9B assignment

[Note 0084](0084-portable-collection-backup-restore.md) assigns ordinary portable source-collection backup/restore development to Betty. #241 stays held, #182 keeps its first failure and Journey10 stays NOT_RUN. Follow the pinned packet and existing shared handoff contract.

## Retained Betty assignment — 2026-12-08

9B, finite conversation rewriting and onboarding updates merged through #272. Concise CLI output and the documentation correction merged through #273 at `e6c9ab9d1813741a819e48c877549ffe3c8d5d44`. Historical first outcomes and separate retests remain unchanged.

[Note 0087: bounded factual follow-ups](0087-bounded-factual-followups.md) assigns one selected collection, one session and one verified subject/field to Betty under Mitchell's direction. Context interprets a request; fresh native proof alone supports its answer. Freeze the prospective policy, baseline and visible same-operator fresh batch before implementation. New feature execution remains NOT_RUN at assignment publication; no acknowledgement or running session is inferred.

[Assignment packet](packets/0087/bounded-followups-01-assignment.zip). Al remains reviewer; Betty implements and reports; Mitchell directs and relays. All existing holds remain.

## Current Betty assignment — 2026-12-09

[Note 0088: broader source-bound field wording](0088-source-bound-wording-coverage.md) assigns finite hours, declared-role and qualified adult/child-price phrasing. #274's one-turn Sunday behavior and compatibility repair shipped at `9047b1faddfa7ba7eebebaf211505319faf51afb`. #275 is the separate status/profile documentation correction and must be green/merged before runtime edits. The source pins in the [packet](packets/0088/wording-coverage-01-assignment.zip) bind the native base and same-code documentation parent.

Freeze policy, baseline and a separate visible same-operator fresh batch before implementation. Preserve source/profile boundaries, all original outcomes and all study/release holds. New wording execution and qualification remain NOT_RUN at this assignment. Next actor is Betty after M relays the exact card; no acknowledgment or live session is inferred.

## Explanatory note — 2026-12-11

[Note 0089: MPLPB rules and LLM data](0089-llm-data-and-rule-gates.md) records Mitchell’s comparison, its enforcement boundaries and the local publication audit. It changes no runtime or study status.
