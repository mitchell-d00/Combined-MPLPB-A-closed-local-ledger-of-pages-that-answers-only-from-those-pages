# Betty assignment — Casting 9B / Note 0084

Last reviewed: 2026-12-08.

Run ID: `casting-9b-01`. Role: Betty — implementation, measurement and first-result retention.

M authorizes **ordinary development of a portable source-collection backup and validated restore**, with no blind subject/judge relay. The original Journey 9 stop is retained. This is a new named feature/qualification, not a retry or regrade of that stopped attempt. Journey 10 stays NOT_RUN during this assignment.

## Start and delivery

Verify the pinned packet's SHA-256, CRC, exact inventory, every member hash, run/note binding and unchanged HANDOFF-CONTRACT.md. Use the literal assignment commit in the relay card as the implementation start, based on product main `292e643b7dc1428fb25ed9fa46847205872c195e`. Do not guess HEAD. Recover AGENTS, HANDOFF/update, the current working state and existing attempts before writing. If this run already has a first result, preserve it and reconcile; do not restart it.

Create **one new ordinary implementation draft PR** and isolated worktree/branch for `casting-9b-01`, linking the Al assignment draft. Publish original outputs and the final evidence ZIP under `handoff/betty/casting-9b-01/`. Return to Al/M there with a literal exact-commit ZIP card. Routine testing, GitHub publication, remote verification and neutral Imp receipts are authorized within actual permissions. Use the repository as transport; M need not carry files between blind sessions. An ordinary implementation agent is not an independent study participant.

Before implementation, freshly check the source pin and source CI and inspect live main branch rules. At preparation, main requires strict `archive-first` and `regression` checks, app15368. Source main and the previously tested candidate have identical Git trees; the final premerge candidate passed13 checks. Record current observations, not inherited assertions. The assignment-only draft has separate CI: pending may coexist with source inspection/design/development, but a required failure stops advancement. **Do not claim acceptance or finish the return until required checks at the actual implementation reporting head pass and the published evidence passes remote readback.** A later reporting-only head gets its own CI observation.

## Product job and boundary

A user selects one saved user-created collection, explicitly downloads a portable versioned backup, opens a clean second installation/browser context, explicitly restores that backup and uses the restored sources offline. The backup must preserve actual original source bytes, sealed records/revisions and capture/lineage, not reconstruct a replacement from exported transcript text. Both existing host browser API/transport and generated standalone browser UI must expose the operation through documented controls.

Native starting points are `tools/exploration_store.py` (collection index and per-collection store), `tools/topic_chat_sources.py` (topic capture/history and manifests), `tools/ledger_ui.py` (App/browser routes), `browser/bridge.py`, `index.html`, `JAVASCRIPT-API.md`, `tools/build_browser_runtime.py`, and collection/policy/browser tests. Documentation already states the missing portable format in `docs/USER_BUILT_COLLECTIONS.md`; preserve that statement's historical source pin and update current capability docs only after implementation/testing.

This separate assignment **does authorize the narrowly necessary new collection export/restore API, storage helper and UI** that Note0083 did not. It does not authorize a general filesystem import, arbitrary executor, relaxed source eligibility, extra host privileges, source-truth/authorship claims, or redesign of unrelated runtime policy. Keep dependency-free native operation where feasible, and support the actual bundled browser runtime.

### Freeze the v1 contract before first qualification execution

Inspect the actual storage contract first. Commit a prospective format and acceptance plan, then concrete new synthetic inputs, expected positive/negative outcomes, commands, resource limits, API/runtime pins and supported environments before executing them. Choose a simple versioned standard-library/browser-compatible format; record its schema, integrity coverage, complete inventory and limits. Hashes detect inconsistency against the supplied archive; they do not authenticate a sender or prove original source truth.

The v1 unit is **one source collection**, including its index entry, all required original captures, sealed pages/revisions, lineage and required topic/crawl provenance. Derived rebuildable views may be excluded only when documented and rebuilt under existing checks. A missing or inconsistent original must stop export/restore, not be silently repaired. Preserve record IDs and native provenance restrictions. Detect and reject unsupported collection states rather than dropping them from a purported complete backup.

Global saved chats/session notes, credentials, specialist work databases, other collections, local browser profiles and bundled application corpora are outside this v1 unit. State these exclusions plainly in UI/API/docs. Do not call it a complete workspace backup. Any collection-local retained metadata needed by source history remains in scope. Export selection and restore are explicit user actions. No export/restore may execute source text or import credentials or executable authority; data never grants itself new policy rights.

Define a safe collision rule prospectively. The default must not overwrite an existing collection or silently reassign source identity. A conflicting ID/name must produce a clear refusal (or explicit separately documented non-destructive import choice), preserving all prior destination bytes. Validate everything before making the collection active, stage writes away from active collections and define the atomic commit/rollback boundary. Test a registry/storage commit failure. Do not claim power-loss, concurrent external-writer or distributed-storage durability without separate evidence; a quiescent single-operation snapshot contract is acceptable when stated.

## Required coverage — engineering qualification, no independent users

ACCEPTANCE.json gives the required classes; freeze concrete cases and their denominators before the first run. Include meaningful positive and negative controls. Implement the general operation, not branches on fixture names, known IDs or expected answers.

1. A new synthetic UTF-8 collection with multiple sources, a retained source revision and capture history exports intact; original collection contents remain unchanged.
2. Restore into a genuinely separate fresh browser storage context/installation. Verify original bytes, record/revision/manifest pins, history and exact cited answers plus expected absent-field refusal. Two contexts on one machine are not two physical devices; say what actually ran.
3. Use the real generated standalone UI and documented page API offline after separately recorded local setup. Close the exporting context before restoring/reopening; retain actual browser outputs and observed network requests. No model calls. Mocks/source grep do not establish UI/offline execution.
4. Changed bytes or mismatched hash, missing/extra/duplicate member and malformed inventory are rejected. Original destination/source collections and unrelated saved state stay unchanged.
5. Unknown schema version, traversal/absolute/unsafe paths and exceeded frozen size/count/decoded-byte limits are rejected before active-state mutation. Apply the format-relevant cases; do not pretend an unsupported archive structure was exercised.
6. An existing destination collection collision is handled under the frozen non-destructive rule; the prior collection remains usable with identical bytes/metadata. Export/restore leaves unrelated collections and global saved chats untouched.
7. A failed staged restore/registry commit leaves no partially active collection and permits inspection/recovery under the documented retry contract. Preserve its first output/error. No silent retries of a frozen case.
8. Native eligibility, captured-source restrictions, seals and declared provenance remain effective after restoration. Supplied archive metadata cannot grant host permissions, source truth, authentication or broader external delivery. A prepared invalid native capture/seal is refused; independently verify the refusal and unchanged state.

Where collection topic/crawl states are supported by v1, include a prepared local fixture for them without a live web acquisition claim. If a mandatory stored form cannot be preserved, return the specific product scope gap; do not silently narrow 'complete source collection.'

## Development and verification

Retain the initial missing-feature baseline/source inventory separately from feature results; do not relabel original Journey9 as an executed baseline. Preserve every first setup/test failure. A justified correction gets a new candidate pin, a distinct retest and the original logs/grade. Ordinary iterative development is permitted; it does not replace the first-result record.

Commit and archive the implementation candidate plus necessary public fixtures; verify SHA-256/CRC/inventory/member hashes and execute from a fresh extraction. Report scoped archive omissions. Run meaningful existing collection, policy/source capture, host/browser transport, JavaScript API, standalone/WebAssembly and packaging tests affected by the change. Keep unrelated frozen engines byte-identical, including the v1 sorter file and its existing golden hash. Maintain documentation/API help/discovery, current status/result indexes and repository hygiene under AGENTS. Tests of the new feature are not re-executions of old study populations.

For acceptance, verify saved outputs/receipts independently of Betty's prose. Publish one evidence ZIP with the prospective plan, source pins/manifests, initial observations, actual inputs/outputs/errors/statuses, first results, separate retests, compatibility, source-after hashes, limits, contract and member manifest. Fetch exact published bytes, check outer hash/CRC/exact inventory/member hashes, post own UTC/pin/path/hash/previous-seal receipt and neutral Imp return. Record pending CI accurately, then complete final exact-head required gate observations without silently rerunning a failed workflow. Stop and report a required-check failure or unresolved technical blocker; a clear retained stop is an acceptable return.

## Holds and stopping point

- **#241 stays held:** no live subject, key, judging or reveal release; no blind-session relay or new participants.
- **#182 remains its recorded failed experiment:** no repair, rerun, release or regrade of Eyes Open in this task.
- Preserve original Journey9 STOPPED_BEFORE_EXECUTION, Journey10 NOT_RUN, original Mnemosyne/Charon closures, r1 stops, Asclepius12–14 NOT_RUN, independent user/Outside/BOA NOT_RUN, and #160/#163/#237 open.
- No main merge, release, deployment, Site write, external repository change or further batch under this assignment. The Nabu turn-card synchronization bug is separate work for Al; don't mix it into this product feature.
- Stop after the bounded 9B feature/qualification return. Al reviews, then M directs any next work. Do not silently start Journey10.
