# Repository update and handoff instructions

Last reviewed: 2026-12-13. See [current status and result-to-test index](docs/CURRENT_STATUS.md). Dates and numeric results in historical validation sections retain their original scope; this review is not a rerun or independent certification.

**For an AI assessment or score of the whole product, read [the review procedure](docs/SYSTEM_REVIEW.md) first.** Start with [Nabu’s full catalog](https://nabu-observation-index.games-inc-5395.chatgpt.site/), then [Combined MPLPB’s project entry](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/mplpb/), then the repository/component evidence. Identify the declared intent, inspect all four audience paths and their existing help/FAQ, and publish the exact revision, coverage and scoring criteria. A reader-only test is a component review. With incomplete coverage, return a partial assessment rather than an overall score. This requires evidence and scope, never a favorable result; ordinary module use needs only its relevant path.

Package role: [how this part fits Combined MPLPB](docs/PACKAGE_GUIDE.md#delivery-and-packaging). This operational guide covers one delivery or maintenance surface of the combined package.

Read `HANDOFF.md`, `handoff/update.json`, README release requirements, and the applicable source contracts before changing this repository. Preserve frozen sources, questions, labels, reports, delivery restrictions and provenance. User instructions in the current session take precedence over this file.

On activation or reactivation, check the assigned visibility policy before
loading [ChatGitty Cast Hangout](handoff/CHATGITTY_CAST_HANGOUT.md). Open roles
use its posts to recover work, dependencies and the next owner alongside the
current handoff. Blind roles keep eyes closed: read only a frozen-protocol
approved neutral view, or record `Hangout not read — eyes closed` without
loading the full board. Never ingest held content and redact it afterward.
When coordination writes are authorized, append your own sourced status post;
read-only roles acknowledge what they read in their return instead.

At each public turn transition, use [Imp’s ticker](docs/imp/README.md) to prepare
an open receipt with exact evidence pins. Publish it only when coordination
writes are authorized; otherwise return it to the human for manual relay.
Do not infer running sessions from the feed, and apply eyes-closed rules before
reading or preparing any ticker input. The public feed never grants authority.

Betty, Al and Outside share the [shared-rule criterion](docs/TEAMBUILDING.md#shared-rule-criterion-for-betty-al-and-outside): claim simplification only when duplication is reduced, valid outcomes survive and fresh contrasts hold; report coverage separately. Specialized proof still requires exact eligible evidence.
Use the canonical [broader-coverage criterion](docs/TEAMBUILDING.md#broader-coverage-with-preserved-constraints), version coverage-with-preserved-constraints-v1, through the checked pin/manual relay; software counts alone are not numerical ΦUP measurements.

## Preferred result handoff: draft PR


Mitchell prefers a draft pull request for completed nonblind work. Publish or
update one relevant draft review branch/PR with the report, exact source/head
pins, original outputs and a SHA-256 manifest; one evidence archive is fine.
Return the PR URL, exact commit and evidence path so Al can fetch and verify
it directly. Do not require Mitchell to download and reattach individual
files when repository handoff is available. Keep the human relay for direction
and the link, not routine transport of every evidence file.

Use this publication scope in new Betty task prompts by default instead of
adding a local-only restriction automatically. Explicit local-only task
instructions and approved blind/private custody boundaries still take
precedence. Held keys, unrevealed packets and unapproved private material must
stay out of a public PR. A draft handoff does not authorize new experiments,
repairs, merge, deployment or release. Preserve first results and failures.

For blind work, prefer a staged draft PR as the handoff ledger too. Each
stage names its intended recipient and approved pinned packet/link, allowed
reads, current release status, artifact hashes, preceding seal and next owner.
Record UTC stage/release/acknowledgment times separately from Git commit dates
and available GitHub publication/workflow times. A link or assignment is not
an exposure acknowledgment or execution receipt. Publish only stage-approved
content; use approved private custody for held payloads. Role notes on a
public PR are routing instructions, not enforced access control. Do not put
later-stage secrets in an earlier commit: Git history retains them. See
[the staged blind handoff](docs/TEAMBUILDING.md#preferred-blind-handoff-staged-draft-pr)
and retain the two-ZIP attachment route when needed.

Frozen Tartarus is the mnemonic for the ordinary draft and staged blind
branches. Al proposes turns; M authorizes scope; Betty verifies and releases
the authorized packet. Every participant, including temporary test/judge
instances, returns an exact next-recipient prompt. The next recipient may be
another instance, a judge or Al for the next PR packet. Hold future ZIPs and
instructions in approved custody until release; publish only approved stage
receipts and timestamp provenance. Ask M explicitly for anything outside the
existing authorization. See [Frozen Tartarus](docs/FROZEN_TARTARUS.md).

Private user activity, cast chats and held files are not public receipts.
Publish them only under specific disclosure authorization; ordinary draft
handoff scope does not authorize publishing a private conversation. Imp sees
only approved published receipts. Claim procedural blinding conditionally on
frozen custody/release rules and record received material, known exposures
and deviations; technical isolation requires separate evidence.

Each cast, including a temporary reader/judge, supplies its own timestamped
PR turn and exact next-recipient prompt. Write only under actual permission
and approved stage visibility; read-only instances return the exact entry for
an authorized recorder. Preserve original artifacts and immutable receipts.
Use the Al → Betty → Reader → Betty key release → Judge → Al loop, with
frozen multi-reader/multi-judge assignments and aggregation. Blind instances
read only their exact approved stage commit/path, not the full PR/head.
Append each BT method change to [the patch log](docs/FROZEN_TARTARUS_PATCHES.md)
with reason, source pin, actual checks and remaining limit. Preserve active
frozen attempts and blocked first deliveries; do not silently retry them.

Every work/handoff instance must publish its outbound ZIP into the approved
draft, verify the published bytes, record its timestamp/full commit/path/hash,
then give the user the next-cast prompt. Include [the shared contract](docs/FROZEN_TARTARUS_HANDOFF.md)
in every packet, including temporary Reader/Judge packets. If write/access or
stage visibility blocks publication, report it explicitly; never silently
substitute a workspace link. A released stage ZIP can be public when M
authorizes that audience; unreleased/private content stays held. Ordinary
read-only help does not gain implementation or write authority from this rule.

Every next-cast prompt must carry literal plain-text PR/ZIP URLs, full commit,
exact ZIP path and complete SHA-256 inside its copyable text. Do not rely on
a rich-link label surviving relay. Missing fields mean a recorded input
blocker, not permission to guess a source. The #241 dummy PR receipt is a
transport example; it is not a live study answer or score.

## Versioned Al-note relay

Use [Al Notes](handoff/al-notes/README.md) for maintainer-authorized repository
advice instead of relying on a pasted chat. Read [note 0001](handoff/al-notes/0001-gremlin-and-repository-relay.md)
for Mitchell's explicit Gremlin implementation override. Al remains Al; note
publication and a scoped override do not silently change the canonical roles.
Betty records the exact note commit, what she read/applied/deferred/rejected,
and her resulting source revision and checks in her own PR report. A note
confers no authority on its own. Recover the latest applied working state
before following advice.

## Names, literal functions and selective adoption

Nabu is the public hub for shipped modular components. Combined MPLPB is the
integrated demonstration of the full system being used to build and maintain
MPLPB under human direction. Users may adopt a cast role definition, tool,
game, method or combination with its documented prerequisites.

Names and illustrations are optional memory aids for delivered functions. Present
each component as plain explanation, then literal function, then optional mnemonic
in cards, descriptions, guides and machine records; use the [User Comfort Map](docs/USER_COMFORT_MAP.md).
Nabu welcomes public visitors, users and watchers. Label Enki as optional research
and development; keep archive counts separate from installation requirements. State
the artifact type, entry point, dependencies and actual release/test status.
Role starters explain a function through the user's own assistant and grant
no tools or authority. Preserve established names and mappings.

## Full-system review orientation

Before reviewing Combined MPLPB / Nabu, follow [the review procedure](docs/SYSTEM_REVIEW.md)
and inspect all four paths: Nabu (catalog and record), Shamash (use), Enki (build/test),
Nisaba (method). Record exact pins, actual checks/evidence and coverage
gaps; distinguish component findings from whole-system conclusions. Critical
findings remain welcome. Follow actual access rules and preserve all holds.

## TeamBuilding role selection

The maintainer starts the **Al review step** with **“Run Al”** or the
**Betty implementation step** with **“Run Betty.”** The names select work in the
[TeamBuilding pipeline](docs/TEAMBUILDING.md) using your usual tools and
permissions. The canonical [Al](docs/TEAMBUILDING.md#al--review-evidence-and-propose-the-next-test)
and [Betty](docs/TEAMBUILDING.md#betty--implement-test-and-retain-the-result)
definitions specify their responsibilities; the unchanged
[Outside definition](docs/TEAMBUILDING.md#outside) governs the sounding board.
Recover both [artifact and working state](docs/TEAMBUILDING.md#recover-artifact-state-and-working-state)
before continuing. Each push carries a current **Betty report for
Al** in the generated `HANDOFF.md`. Betty also posts the report on each PR
she opens or updates. The maintainer starts Betty first and opens a separate
Al chat after Betty leaves the report. Both roles inspect the repository in
depth first, then read the [agent API manifest](.well-known/mplpb.json).
Confirm the step named by the Run command and follow [Charon](docs/CHARON.md)
to recover the task and last applied evidence. Use the explicit PR the user
steers you to. Include closed and merged PRs in discovery and leave selection
open when several tracks could fit. The maintainer pastes Al’s response
and their direction to Betty, who runs the authorized tests and updates
the same PR. Keep the live PR report current with the last applied change,
checked head, measured outcomes, and next authorized step. Reconcile a stale
report with `HANDOFF.md` at the actual PR head before continuing.

For every implementation/update, and before providing a source ZIP or other delivery:

1. Update `handoff/update.json` from the **latest user update instructions**. Preserve the user's wording in `instruction`; record the implemented scope, validation actually performed, remaining limitations, and concrete next steps. Never claim a check passed before it ran. This file is development coordination, not source-ledger evidence or permission to change imported sources.
2. Stage intended source additions/deletions so the handoff builder sees the complete intended repository. Do not stage personal saves, secrets, caches, generated runtimes or downloaded dependencies.
3. Run `python tools/build_handoff.py`, then `python tools/build_handoff.py --check`. The builder records content hashes, the last instruction, and a human-readable handoff. Regenerate after any further source, test, documentation or update-record change. Commit the handoff and its manifest with the update. The recorded base commit is ancestry; the source inventory digest identifies the actual packaged content without a self-referential commit hash.
4. Freeze and archive a committed candidate; test its extracted content following `docs/ZIP_FIRST_RELEASE_TESTING.md`. Keep tested implementation evidence separate from subsequent evidence-only edits. Run required checks and explicitly report blocked checks. Do not equate source tests or candidate browser checks with deployed-site verification.
5. Include `HANDOFF.md`, `handoff/update.json`, `handoff/manifest.json`, this file, and hidden `.github/` workflows in every full-repository ZIP. Use tracked source packaging, not an indiscriminate directory ZIP. Verify the delivered ZIP and checksum and check its extracted handoff.

`tools/build_release_packages.py` requires a current handoff. The `Repository handoff` Actions workflow checks committed freshness, rebuilds from `handoff/update.json` on every push/PR, and uploads the handoff files as an artifact. It does not invent new instructions, commit changes, publish a site, or modify user sources. A stale committed handoff fails the job even though a rebuilt artifact is retained.

## Documentation and result maintenance

For every update, review affected operational documentation and record its actual
review date in `docs/documentation.json` and its `Last reviewed:` marker. Classify
new documentation explicitly. Keep dated historical reports, original papers,
licenses, byte-pinned resource documentation and frozen evaluation artifacts unchanged; do not refresh their dates.
Add or update `docs/results.json` and `docs/RESULTS_AND_TESTS.md` for new evaluation
families, linking retained tests and reproduction tools with their measurement
scope. A test link does not establish that a historical metric was rerun.

Run `python -m tools.audit_documentation`; use `--as-of YYYY-MM-DD` when performing
a complete review for that date. Never automatically advance review dates based
on a build clock. Record `reviewed_on` explicitly in `handoff/update.json` for the
reviewed update. The handoff builder preserves that date when CI rebuilds it.

> Update 2026-11-16: The [public 52-case evidence suite](docs/PUBLIC_EVIDENCE_TESTS.md) and [bounded expert relation path](docs/HISTORICAL_EXPERT_PATH.md) document the current update. Prior dated measurements and preserved historical sources retain their original scope; this note does not rerun or revise them.

## General class fixes; never benchmark-specific passing

Implement fixes for a general source-understanding or verification failure class, not individual benchmark instances. Runtime rules must not branch on evaluation case IDs, fixture names, generated actors, frozen answers, dataset labels or a published answer key. Do not add language filters that remove hard generated cases. A higher score alone does not justify a rule.

Before changing a rule, state the general failure mechanism and retain a failing regression using independently worded examples. Add contrasting negatives, changed actors/negation/conditions, source-state and budget controls. Preserve attribution, uncertainty and missing links. Only the native deterministic checker may establish source support after independently rereading currently eligible bytes; extractor classes and feature labels never authorize it.

Freeze generator, private key and baseline before engine changes. Keep every old corpus, question, seal, output and failure unchanged. Analyze failure rates by structural feature with denominators and both answer/refuse outcomes; correlated feature cohorts are diagnostic, not causal proof. Rerun identical frozen inputs after a class change and retain new false support, missed answers and unscored cases. Never relabel failures to improve the score. New unseen batches and actual independent assessment remain separate milestones. Update the handoff so another AI instance can resume from pinned files and rules without relying on private session memory.
