# Al Notes: versioned repository relay

Last reviewed: 2026-12-04.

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


## Current integration assignment — 2026-12-04

[Note 0079](0079-mnemosyne-current-output-integration.md) gives Betty the
small product integration Mitchell requested: a host-only native work-system
report that checks the current saved output and its linked supporting records
before returning ready. The existing request command is the actual consumer.
The [packet record](packets/0079/PACKET.json) identifies the checksum-bound
assignment ZIP; implementation and integration checks remain NOT_IMPLEMENTED
and NOT_RUN until Betty publishes their retained evidence.

The original Mnemosyne sprint remains closed. The Asclepius r2 closeout at
`74f9d084ee1d45c8443315ef690cf7c4c31580f4` retains 9R 8/8, 10 10/10,
11 12/12 and the prerequisite stop before Turn 12; 12–14 remain NOT_RUN.
This assignment creates a consumer candidate for later review, not a restart
or regrade. The dated December 3 projection above remains historical.


The [Note 0079 Al review](reviews/0079-current-output-review.json) records
Betty's #249 product implementation at
`cb805ee35c3ba58b7c0db3fabcebd0ca47e71b14`, checked original/retest
archives, independent software test replays and the exact-head CI observation.
The review ZIP is `reviews/0079-current-output-review.zip`. Review is not
merge, release, deployment or a new blind experiment.


The [Note 0079 release receipt](reviews/0079-current-output-release.json) records
Mitchell’s authorized shipment in #249 at
`4483fbac91a28e4882484c9fece6f6e6a30a3041`, the passed production deployment
and actual published native-package verification. The corresponding receipt
ZIP retains the exact public native binary and verification records. The Al
coordination branch is not the product runtime. Original study outcomes and
held packets remain unchanged; no next experiment is assigned.
