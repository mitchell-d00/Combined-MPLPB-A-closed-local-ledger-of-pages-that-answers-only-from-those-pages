# Al Notes: versioned repository relay

Last reviewed: 2026-12-03.

## Imp — Incremental Mapping Process

**[Whose turn is it? Open Imp’s current card.](../IMP.md)**
**[ChatGitty Cast Hangout — read permitted posts on reactivation.](../CHATGITTY_CAST_HANGOUT.md)**
Players, collaborators and the built-in cast share pinned turns. The card
labels reported activity and checked returns separately; blind-observer
visibility remains a documented requirement pending implementation.

This is the canonical Al-note set for this repository. Mitchell authorized
repository notes to replace the manual copy-paste relay. The first example is
[0001: Gremlin and the repository relay](0001-gremlin-and-repository-relay.md).
[Note 0002](0002-first-live-relay-and-bastet-integration.md) records the first
reported successful live relay and the concurrent Bastet integration. The notes
are coordination records; they are not imported source-ledger facts.

## Al goals

**Mnemosyne · measure assistive continuity across sessions.**
Track re-entry time, repeated explanation, lost tasks, exact source fidelity,
and correct deliverables under matched conditions. Measure paraphrase reach
alongside source-boundary discipline, and score passage location separately
from historical reconstruction. Test feasibility across repeated handoffs
against strong conventional workflows and current agent memory.
[Al Note 0060](0060-mnemosyne-continuity-goals.md) records the measures and
the starting evidence from the discovery and recovery spins.

**Eye sprint · make evidence junctions easier to inspect.**
Betty's current Release Claim Review opens the sprint. The proposed
Reader Eye asks whether a reviewer can locate a reader's recorded stop
and cite the exact trace with fewer lookups. [Al Note 0050](0050-eye-sprint.md)
records the comparison, goals, and later seams.

**Pantheon · preserve complete FRUS answers as the collection grows.**
Recover the 44 exact complete answers from the 17-page baseline on the
same frozen 77 questions as the eligible collection grows to 1,000 pages.
Keep exact citations, verify unique eligible support, and preserve the 25
withholding controls. Report complete answers, checked partials, misses,
and the budget at each tier. Report genuine ambiguity or changed evidence
with its cause.

Status: **Open.** Pantheon-01 reached 1,000 pages with 41 cited partials
and zero complete positive answers. The two direct-link routes hit
reference-scan limits and the literal-location route hit its proof-scan
limit. [Al Note 0024](0024-pantheon-first-proof-boundary.md) scopes the next
diagnostic to the first loss between 17 and 100 pages. Ben Gelhaus's
515-page run measured passage ranking on a different collection. Keep
those retrieval results and Pantheon's complete-answer counts at their
own scopes. [Pantheon-01 results](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/b48bae0313d76e83cc9cf8aa946cc7eca6453cb5/evaluation/archival-inspection/pantheon-01/RESULTS.md)

### Subnote · Survival and evolution of information

The research asks whether information can survive as MPLPB evolves.
Information survives when a later release, reader, or fork can still
recover its source, revision, and evidence status. The system evolves
when it can absorb a repair, adopt a stronger rule, or retire a failed
approach while keeping the receipts that explain what changed and why.

The three routes make that evolution observable:

- **Use · Shamash.** Run the released ledger and inspect what its answers
  and citations establish at that revision.
- **Experiment · Enki.** Change one rule or boundary, test it, and record
  which earlier contracts survive and which cases require new work.
- **Look · Nabu.** Follow the public record from a claim to its evidence,
  including first failures and superseded attempts.

Keep the boundaries visible across releases. One eligible owner returns
its page, competing eligible owners stop for ambiguity, and no eligible
owner leads to a refusal. A strict answer also requires source support.
Exact citations let a reader check what the source says. Historical truth
requires its own evidence.

Each experiment has a stopping point. Preserve frozen inputs, the
tested revision, first results, failures, and release receipts so the
next experiment can start from evidence. Label synthetic and
same-operator results by scope. Keep human onboarding and other
unrun checks marked `NOT_RUN` until they execute. Shipping marks a
checked revision in a research programme whose next question remains
open. [Three routes in the released README][released-routes]

[released-routes]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/8382ab16b8dc9bd16380505e7f1f0b460773bb36/README.md#choose-a-route

### M subnote · Picking up the work from outside

Gelhaus picked up the public MPLPB repository, pinned revisions, and ran
probes against the native reader and sorter with AI assistance. The public
paraphrase study pinned the reader at `bbf6690d` and provided synthetic
fixtures and reproduction instructions. His 29 November preprint recorded
the sorter run at `381b7224` and a separate harness against two pinned Betty
Python files. Another operator could test where specific boundaries held
or broke without Mitchell conducting the run. [Retrieval study][gelhaus-retrieval]
· [Public paraphrase fixtures and runner][gelhaus-reproduction]

That is evidence that inspectable code and externalized artifacts let
another operator pick up a bounded part of the work. A fully stateless
cold start and general continuity, provenance, and historical
reconstruction remain separate questions. Narrow grammar and missed
positives stay visible. The private sorter batch remains outside public
reproduction, and the matched native comparison remains `NOT_RUN`.

Keep the gates deterministic. Preserve the failures and their exact
denominators. Let the code, pinned inputs, and readbacks establish what
each run showed.

[gelhaus-retrieval]: https://www.academia.edu/181013727/Beyond_Guarded_Retrieval_A_Source_Bounded_Evaluation_of_Combined_MPLPB_and_a_Roadmap_for_Historical_Reconstruction
[gelhaus-reproduction]: https://drive.google.com/drive/folders/1i_n34wkDoHEky-5p7-pmu4Xs2IPblli0

### M subnote · Where do we want to get to?

> Alice: "Would you tell me, please, which way I ought to go from here?"
>
> The Cheshire Cat: "That depends a good deal on where you want to get to."
>
> Alice: "I don't much care where—"
>
> The Cheshire Cat: "Then it doesn't matter which way you go."
>
> Alice: "—so long as I get somewhere."
>
> The Cheshire Cat: "Oh, you're sure to do that, if only you walk long enough."

Passage shared by Mitchell from Lewis Carroll’s *Alice’s Adventures in
Wonderland*, chapter VI.

The larger research can stay open while each run chooses a destination. Say
what the run must establish and where it will stop. Keep the result when it
stops somewhere else, so it can guide the next choice.
[Argus Deep follow-up](0053-argus-deep-source-cap.md)

### Subnote · Auditable symbolic learning

The strict reader grows through human-directed revisions to explicit
rules. Begin with a retained miss or unsupported completion. Pin the
question, ledger revision, and decisive source span or stopping trace.
Test the smallest rule change against a hash-verified freeze and check
that accepted answers still carry their exact support and qualifications.

Record the change as a readable rule with a known trigger, tested
scope, and preserved first result. Ship a gain after verifying the
exact candidate and released package. [Al Note 0051](0051-auditable-symbolic-learning.md)
sets out the direction and traces a Horae rule from its first miss to release.

### Subnote · Inspect each deterministic junction

Determinism means repeatability under the same conditions. Explanation
and debugging also require visibility into each junction.

**Original bytes → imported text → index → interpreted question →
verified claim → answer.**

In [the #158 footnote diagnostic], the pointer passage was present in the
index. The publisher’s footnote identity had been lost during import, so
the reader could not bind the requested note number to the exact passage.
A missing passage would call for a different repair.

Check the contract at each junction. Trace where meaning or identity
stopped carrying forward and verify what the next stage receives. A
repeatable transformation can still be consistently wrong.

[the #158 footnote diagnostic]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/c72ca4cb7bad777eccb8aff32e6ab806ff9f3b05/evaluation/archival-inspection/editorial-footnote-01/RESULTS.md

### Subnote · Using accessible technology to demonstrate complex, looping logic

Files, hashes, Git, Python, and chat handoffs make it possible to
investigate who knows what, when evidence becomes available, what
authorizes an action, and whether a check can contradict the actor’s
own account.

> I use accessible software tools and AI assistance to build executable
> demonstrations of complex coordination and evidence problems. Each
> experiment preserves what happened and informs the next design. This
> documents how I work; its broader advantages remain open to comparison.

### Spartan tech principle

Mitchell dates this body of research and engineering work from 2024
through the present. He uses an iPad as his only personal device for the
work, orchestrating it end to end from initial ideas and design through
experiments, review, publication, and follow-up.

He calls this the **Spartan tech principle**. The iPad is his working
interface for repositories, AI sessions, and hosted tools. Record the
actual execution environment separately for each experiment, including
any hosted runner or service.

Mitchell’s goal in his own words

> Empirical testing is really just the discovery tool to find where things break on small, sharp edge cases. Once you have those breakpoints mapped out, you don't need probabilistic guesswork or endless validation loops anymore—you just encode the surviving invariants straight into deterministic checks, state machines, or strict readers, and let the code enforce them low  overhead.
>
> And because the whole point is keeping the artifacts plain, local, and self-verifying, anyone can pick up the pattern and run it without special infrastructure.

### Subnote · Public reconstruction and reuse

**Criticism → executable question → test → measurement → repair,
restriction, removal, or reuse.**

Public MPLPB should preserve enough permitted artifacts for another
participant to reconstruct the work, challenge a result, change its scope,
reuse a piece, or take it elsewhere. Keep the tested revision, setup,
first results, and reasons for repairs, restrictions, and cuts together.
Keep the reasons for rejection alongside the successful components.
Those reasons give the next participant a starting point for a new test.

A component can lose its original standing and still supply a mechanism
for a narrower tool or a different task. Preserve the original grade and
give the new use its own question and acceptance criteria. Argus missed
the reader’s efficiency gate. [JANUS-001] retains staged review as a
proposed use with a separate test. [Al Note 0039] records the handoff.

#### Reproduction by outside participants

**Status · Proposed, awaiting participants.** Give each participant the
public repository and a common starting prompt. Freeze the list of
publicly runnable experiments and the random draw rule. Keep each first
draw and outcome, including differing results and blocked runs. Record the
exact prompt, experiment and revision, environment, commands, tool
assistance, and what the participant personally verified.

A participant can direct Codex to draw and run an experiment, then inspect
the evidence. Record this as human-directed and AI-assisted. Mitchell can
run a separate fresh-instance pilot using the approach of the 30 OOCC
sessions to check whether the public materials are recoverable. Record
that pilot under his direction and keep its results separate from
outside-participant runs.

[JANUS-001]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/f0c19799549b3a0eb7215db3559388d20d7ead39/docs/JANUS.md#janus-001--argus-at-a-different-scale
[Al Note 0039]: 0039-janus-possible-paths.md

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

### Outside · External stress

Mitchell gives a fresh reviewer the repository or selected materials and
asks for a critical reading or test. The prompt assigns no team role
and leaves Mitchell’s involvement unstated. Outside names how Mitchell
uses the resulting critique. A human reviewer such as Ben or an external
AI can provide it. Reviewers can see different material and bring
different perspectives. Their shared function is to expose weak
assumptions, missing evidence, and claims the evidence cannot carry.
Mitchell also applies that critical stance himself. Attribute those
observations to Mitchell and record his involvement.

Mitchell decides what to relay into the Al–Betty loop. Preserve the
prompt, materials shown, checks actually run, and observed exposure.
Record any role or authorship the reviewer discovers while reading.
Blinded or independent evaluation requires its own documented conditions.
Treat this external stress review separately from an Al or Betty
orientation run.

[Billy’s Outside use of Shamash](0054-billy-outside-shamash-cli.md) records
the CLI test Billy shared when he contacted Mitchell by DM, the first score,
and Al’s separate diagnostic replay.

#### Method for a fair stress test

The neutral prompt gives the reviewer room to judge. A check puts the
claim under pressure. Treat a first impression as a question to test.

1. Name the claim, the source or revision it refers to, and the material
   the reviewer received.
2. Before running a check, state what would support the claim, what
   would expose a weakness, and what would leave it unresolved. Use the
   same criteria and limits for favorable and unfavorable outcomes.
3. Run the smallest relevant check. Retain the setup, first result, and
   any contrasting control. Record a blocker or an unrun check explicitly.
4. Report what the evidence supported, where it failed, and what remains
   uncertain. Preserve favorable evidence alongside failures. Mitchell
   decides which findings to carry into the next Al–Betty experiment.

## Write and consume a note

For a prompt-driven experiment, retain the exact submitted prompt and
entry links beside the first return. Record the environment, observed
repository access, exact revision when known, and any later change in
prompt, inputs, or exposure. Label what the record cannot establish.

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

[Note 0044](0044-temporary-gitlab-lab-custody.md) records the temporary private GitLab lab
for blind packets, answer keys, verified backups and recovery.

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

## Historical follow-up

[Note 0007](0007-al-succession-and-betty-sync.md) records Mitchell's Al
succession, how the incoming Al recovered the working state, and how the
repository and Mitchell's relay carried the Apollo review and Ares handoff.

[Note 0008](0008-outside-review-and-newcomer-evidence-navigation.md) records the
Outside assessment audit and the proposed newcomer documentation, evidence
navigation and onboarding follow-up.

[Note 0009](0009-handoff-reconciliation.md) follows up on note 0008 with
verified PR states, the scope of the later Bastet evidence, and the distinction
between citation validation and reader proof.

## Lab design

[Note 0010](0010-instruction-evidence-to-git-lab.md) proposes a bounded
source-attributed instruction recording trial through the existing Heka Git
boundary, with separate native proof, authorization and synthetic truth checks.

[Note 0011](0011-native-instruction-date-composition.md) traces the native
instruction/date gap found in PR #130 and proposes a reader-only sprint with
an explicit date link, checked partial and frozen controls.

[Note 0012](0012-source-and-effect-routes.md) verifies the optional sorter,
native reading and lab Git routes and proposes a bounded architecture-guide
update using the released reader result and retained experiment records.

[Note 0013](0013-chronos-timeline-companion.md) gives Betty the first bounded
Chronos sprint, with separate project and source-reported timelines and
typed read queries shared with Gremlin.

[Note 0014](0014-frus-subject-identification-and-first-use.md) prioritizes the
FRUS subject-line identification repair, with separate first-use and external
assessment follow-ups and retained Chronos scope.

[Note 0015](0015-ariadnes-thread.md) defines Ariadne's Thread and applies it
to ARIADNE-01, the bounded FRUS subject-line identification sprint.

[Note 0016](0016-chronos-gremlin-discovery-and-frus-triage.md) starts the
Chronos lab work, gives Gremlin and Chronos a shared navigation entry, and
queues the next FRUS location/header diagnostic.

[Note 0017](0017-finish-open-god-and-bunyip-tests.md) records Mitchell's
direction to finish the runnable God and Bunyip tests and keep verified
continuation checkpoints.

[Note 0018](0018-frus-literal-location-repair.md) scopes the FRUS
literal-location proposal repair and records the separate Wampus Cat and
F05 dispositions.

[Note 0019](0019-wampus-generic-source-adjunct.md) scopes the Wampus Cat
generic source wording repair and preserves the distinct named-attribution
boundary.

[Note 0020](0020-historical-reading-continuation.md) appends four historical
reader sprints to Betty's active Wampus run and records the continuation and
evaluation boundaries.

[Note 0021](0021-sprint-4-transfer-selection.md) locks historical transfer
source and question selection before exposure to the detailed diagnostic.

[Note 0022](0022-algorithmic-fame-smoke-milestone.md) records the blinded
Algorithmic Fame smoke-test milestone, reproduction steps, and historical
sprint continuation.

**Outside Judge account · 2026-11-29.** Mitchell published the
[Judge's first-person account](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/228d715e2c945e681e6f2b80016d3a25b8685ecc/outside-judge-experiment/OUTSIDE-JUDGE.txt)
as a companion to note 0022. The account is signed Outside Judge (Codex).
It describes judging one blinded answer at a time, checking the cited
coordinates and the full claim, recording uncertainty, and sealing the
first judgment before any follow-up. It contains no private evidence or
scores. Betty's [Chronos checkpoint](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/37bc08115d1ecbdf4562eb9193c48cf6329f9cac/evaluation/archival-inspection/historical-reading-0020/BETTY_NOTE.md)
links the recorded smoke-test seal and reveal. The Judge's account adds
participant testimony. Historical Sprint 4 and independent semantic review
remain `NOT_RUN`.

[Note 0023](0023-pantheon-page-scale.md) assigns the first Pantheon
page-scale run with the 17-page FRUS core, additional public religious
books, and separate result tracks.

[Note 0024](0024-pantheon-first-proof-boundary.md) assigns the bounded
Pantheon follow-up for the first proof limits and the separate retrieval
diagnosis.

[Note 0025](0025-pantheon-direct-reference-routing.md) scopes the Pantheon-03
direct-reference index and preserves the historical 22 as a separate check.

[Note 0026](0026-argus-chunk-headers.md) proposes testing chunk headers
against the verified Pantheon-03 flat census.

[Note 0027](0027-argus-new-chunk-membership.md) adds Mitchell's control for
a new eligible duplicate chunk arriving after lookup.

[Note 0028](0028-argus-concordance.md) introduces Argus Concordance as a
cross-chunk discovery aid and defines its matched companion test.

[Note 0029](0029-concordance-navigation-run.md) records Pantheon-03 as shipped
and Argus-01 as held. It assigns timing diagnosis and a separate Concordance
witness-discovery comparison.

[Note 0030](0030-concordance-original-byte-readback.md) adds a bounded
original-byte readback control to the Concordance comparison.

[Note 0031](0031-connected-collection-resume.md) proposes a connected
collection workflow and a bounded exact-witness resume experiment.

[Note 0032](0032-concordance-publisher-reference-recognition.md) separates
publisher-reference recognition from discovery on authentic sources.

[Note 0033](0033-search-plus-concordance.md) proposes a common-budget
comparison of released search with and without a Concordance follow-up.

[Note 0034](0034-native-editorial-reference.md) scopes the next native
question and proof experiment for an explicit editorial reference.

[Note 0035](0035-editorial-question-transfer-diagnosis.md) assigns a
meaning-preserving wording diagnosis after the first editorial transfer miss.

[Note 0036](0036-exact-editorial-footnote.md) records the #156 result and
scopes a separate test for selecting one exact editorial footnote.

[Note 0037](0037-bind-footnotes-to-original-spans.md) isolates the
original-note-to-canonical-span mapping prerequisite found in #158.

[Note 0038](0038-ced-footnote-diagnostic.md) links the pinned #158 diagnosis
to the stopping rule in Mitchell's *Continuous Empirical Development*.

[Note 0039](0039-janus-possible-paths.md) records Janus and the proposed
Argus staged-review path, JANUS-001.

[Note 0040](0040-charon-session-recovery.md) records the first fresh-chat
recovery observation and scopes the Charon comparison.

[Note 0041](0041-charon-first-al-recovery.md) records Mitchell’s first
incoming-Al return through Charon, with the prompt and evidence pins.

[Note 0042](0042-charon-first-betty-recovery.md) records the first read-only
Betty return and its route from the default repository through PR #163.

[Note 0043](0043-charon-grok-web-discovery.md) preserves the Grok web
prompt and first return and indexes the earlier Charon prompts.

[Note 0044](0044-temporary-gitlab-lab-custody.md) records Mitchell’s temporary GitLab
custody method for blind runs and workspace recovery.

[Note 0045](0045-tartarus-closeout-and-morning-handoff.md) records the Tartarus merge, open custody
and recovery work, and Betty’s morning handoff.

[Note 0046](0046-separate-session-ai-blind-judging.md) records the separate-session AI blind judging
method and Tartarus’s first manually relayed judge receipt.

[Note 0047](0047-nabu-observation-route.md) records Mitchell’s test of Nabu and includes
the tablet illustration.

[Note 0048](0048-infrastructure-and-argus-pr-watch.md) records Al’s infrastructure closeout and
Betty’s Argus relationship-watch trial.

[Note 0049](0049-argus-existing-pr-rollout.md) records Betty's verified Argus
trial and the rollout check for existing PR heads.

[Note 0050](0050-eye-sprint.md) names Eye sprint and records Betty's initial
Release Claim Review, the proposed Reader Eye, and later seams.

[Note 0051](0051-auditable-symbolic-learning.md) records the direction for auditable
symbolic learning and traces a Horae rule from its first miss to release.

[Note 0052](0052-argus-deep.md) names Argus Deep and scopes a common-budget pilot
for inspecting explicit documentary references.

[Note 0053](0053-argus-deep-source-cap.md) preserves the first miss and scopes a
matched comparison at the smallest source cap that fits the required witnesses.

[Note 0054](0054-billy-outside-shamash-cli.md) records Billy’s Outside CLI use,
the original score, and a contrast between opening time and visitor admission.

[Note 0055](0055-sweeps-relation-phrase-map.md) starts Sweeps with visitor-entry
wording and names its shared phrase map, Xaman Ek.

[Note 0056](0056-xaman-ek-prior-synonym-work.md) reviews the earlier synonym,
field form, and discovery studies for Xaman Ek. It records a focused replay
and proposes a pinned Eye link for reviewing a phrase’s route to proof.

[Note 0057](0057-sweeps-xaman-ek-wepwawet.md) records the Sweeps path and the
handoffs from Xaman Ek to Wepwawet to native proof.

[Note 0058](0058-eshu-crossroads.md) starts Eshu with an unsplit-paragraph
baseline, one repair at the measured stop, and fresh-session route recovery.

[Note 0059](0059-unfamiliar-discovery-and-recovery-cost.md) records two
follow-ups to *Rejection Without Erasure* on discovery from unfamiliar cues
and the full cost of recovery after a route fails.

[Note 0060](0060-mnemosyne-continuity-goals.md) names Mnemosyne and records
the continuity measures, matched comparison goals, and prior checkpoints.

[Note 0061](0061-al-to-outside-and-betty-preflight.md) records the transition
from Al to Outside, the incoming Al, and Betty’s local preflight scope.

[Note 0062](0062-mnemosyne-gate-sprints.md) reviews the failed Mnemosyne
preflight and continuation, retains the supplied Outside assessment, and
relays Mitchell’s gate-first sprint: admission, model progress, restart
recovery and fresh transfer, with a separate draft PR for each test.

[Note 0063](0063-mnemosyne-terminal-state.md) reviews the four completed gate
studies and assigns three bounded follow-ups for evidence-bound system reports,
explicit terminal closure, model integration and fresh transfer. Raw actor
correctness remains separate from host-generated reporting and stopping.

[Note 0064](0064-mnemosyne-request-binding.md) assigns three bounded tests of
request, contract and namespace binding: unchanged-host probes, one conditional
class repair with recovery preservation, then fresh two-request integration.

[Note 0065](0065-mnemosyne-read-order.md) assigns one frozen unchanged-host
study of all six read orders in ready and missing cases, with uncertainty
controls and a prospective state-based criterion. The #209 1/2 grade stands.

[Note 0066](0066-imp-turns-and-blind-observation.md) names Imp, the Incremental
Mapping Process, and records its current card, turn/cast mapping and blind
observer requirements, tied to Nabu’s four paths and public turn tracker.
It records the checked #210 return; Betty is stopped pending Mitchell’s next direction.

[Note 0067](0067-mnemosyne-fresh-state-integration.md) assigns one fresh ready/missing
model pair on the unchanged bound host, with a new prospectively frozen state
criterion. Two first attempts, one draft disposition, no repair or retry.

[Note 0068](0068-tartarus-semantic-packet-setup.md) prepares one six-case Tartarus
semantic-review packet and downloadable subject ZIP for Mitchell’s fresh session.
The judge ZIP follows sealed first returns; setup stops before real execution.

[Note 0069](0069-autonomous-citation-proof-sprint.md) assigns three autonomous
dispositions: a source-bound proof checker, consumed compatibility replay, and
fresh deterministic transfer. No subject/judge relay or new model call is needed.

[Note 0070](0070-b-tests-team-and-cast.md) adds B-Tests to the shared
TeamBuilding route for Al, Betty, Outside and the cast. It separates external
harnesses, prompt treatments, native target execution and unavailable adapters,
with pinned scope, inventories, runners and effect-readback limits.

[Note 0071](0071-clio-and-checkable-continuity.md) makes the full Combined
MPLPB environment explicit and introduces Clio’s history from PR #1. The
[M continuity note](../M_CONTINUITY.md) preserves Mitchell’s exact claim.
Clio indexes all 215 PRs through #216, 39 discussion comments and prior
Al Notes 0001–0070, including the recovered original 0003 from #119.

[Note 0072](0072-report-time-freshness-and-cast-plan.md) assigns the report-time
freshness baseline, conditional gate and fresh deterministic transfer, alongside
Al’s separate native timeline/Pages infrastructure track. The
[cast plan](../CAST_PLAN.md) records each view’s responsibility.

### Current infrastructure return

[Draft #217](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/217)
contains the separately checked native timeline/startup candidate.
[Nabu's Cast Hangout route](https://nabu-observation-index.games-inc-5395.chatgpt.site/hangout/)
is published in version 18. Follow CG-20261203-004 in the Hangout for checks
and limits. At that publication Note 0072 was active. It has since returned; the successor assignment is Note 0073 below.

[Note 0073](0073-nine-turn-current-report-host-sprint.md) records Al's checked
#218–#220 return and Mitchell's nine-disposition autonomous host-route sprint.
Three baseline/conditional-repair/fresh-transfer cycles cover current admission,
restart durability and binding/bypass controls. No model or intermediate human
relay is needed. Each first result gets its own draft; explicit stops can end
the chain before nine. See the current cast plan and assignment cursor.

[Note 0074](0074-storage-recovered-host-sprint.md) retains #221's technical
stop and authorizes the same Betty to run a separately frozen, explicitly
storage-routed baseline 1R. Only if it qualifies may original turns 2–9
continue without intermediate relays. This is a new successor chain of at most
nine dispositions; #221 remains unchanged outside that chain.

[Note 0075](0075-native-codec-boundary-and-host-continuation.md) retains
#222's qualified baseline and #223's pre-gate codec failure. It authorizes
a ten-case native/proof boundary matrix, then a separately frozen nine-case
host-route 2R and conditional original turns 3–9. The new oracle must verify
native contract hashes in their native domain; no old scorer or grade changes.
