# Frozen Tartarus — method patch log

Last reviewed: 2026-12-04.

This log records the patches M and Al make while using BT/FT. A patch is a
method or documentation change, not an additional successful experiment.
Earlier patch IDs are assigned here for navigation; they are not historical
release numbers. Prior first failures, grades, source pins and custody limits
stay intact. The [machine-readable log](../.well-known/frozen-tartarus-patches.json)
contains the same entries and turn protocol.

## Canonical loop and temporary casts

**Al → Betty → Reader → Betty releases key → Judge → Al.**

Al and Betty are the recurring research/implementation loop under M’s
direction. A run may branch to `reader-1`, `reader-2`, and separate `judge-1`,
`judge-2`. These are temporary aliases, not additions to the permanent cast.
Freeze assignments, required returns, allowed views and budgets before
exposure. Each Reader submits one original answer/return ZIP and hashes.
Betty verifies and seals all required returns before releasing the approved
judge packet/key. Each Judge supplies one first score and its seal/readback.
Al reviews the released results and returns the assessment to M. M decides
whether and how Betty continues; Al does not authorize work by proposing it.

Keep other readers’ answers and other judges’ first scores outside each
participant’s approved first-attempt view. Freeze aggregation, disagreement,
tie and missing-score handling before judging. Use separate access/custody or
held payloads where needed; procedural eyes-closed rules are not technical
isolation. A blind instance fetches only its approved exact commit/path,
not the moving PR head or full diff. Keys, mappings, future packets and private
activity are published only within the specific authorized stage/audience.

## Every cast’s timestamped PR turn

Every permanent or temporary cast supplies its own turn record and
**Give this to [next recipient]** prompt. An authorized writer edits only its
own current turn section in the study PR and retains the previous record at
an immutable pin. Keep the original return ZIP/score bytes and an append-only
turn record. A mutable PR paragraph alone is not a seal. Corrections get a
new entry identifying what they supersede; do not overwrite first evidence.

A read-only guest cannot create write access by adopting a role. It returns
the exact timestamped entry and addressed prompt to M or Betty. The authorized
recorder distinguishes `actor` from `recorded_by` and retains that relay.
Do not claim an edit, acknowledgment, execution or seal before it exists.

Record run/turn ID, actor/role, phase, actual UTC recording/observation times,
M authorization, approved view, artifact commit/path/hash, preceding seal,
received material, known exposure/deviation, and the next recipient/prompt.
Release, acknowledgment and lock times stay null until observed. Git dates,
PR edits and actual reads are different events. Publish only the neutral
metadata approved for that audience; Imp does not observe private sessions.
Existing authorization can cover conditional transitions; ask M only when
the next action exceeds it. New rules do not silently change an active freeze.

## Patch entries

### FT-P01 · One pinned draft handoff

Recorded 2026-12-04. Status: adopted.

**Reason:** Downloading and reattaching each evidence file makes the human a file transporter.

**Patch:** Use one draft PR URL, full commit, artifact path and SHA-256; permitted readers fetch directly.

[Published source](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/commit/d68376860e7e88e595097fed827adeda08adf346)

Evidence: [https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/238](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/238)

### FT-P02 · Stage-specific blind ledger

Recorded 2026-12-04. Status: adopted.

**Reason:** A moving PR head and a full packet can expose information before its turn.

**Patch:** Release only stage-approved links/ZIPs at immutable pins; retain future payloads in approved custody.

[Published source](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/commit/4e292d5ffc72cbe84d86707fc95ff1a72c2c8211)

Evidence: [https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/188](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/188) · [https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/212](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/212)

### FT-P03 · Address every next handoff

Recorded 2026-12-04. Status: adopted.

**Reason:** A return without a named next recipient leaves M to reconstruct the route.

**Patch:** Every permanent or temporary participant supplies Give this to [recipient] and the approved next prompt; Al plans and M authorizes scope.

[Published source](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/commit/4e292d5ffc72cbe84d86707fc95ff1a72c2c8211)

### FT-P04 · Custody, byte identity and separate timestamps

Recorded 2026-12-04. Status: adopted.

**Reason:** A ZIP hash is not secrecy; a Git date is not proof of recipient exposure.

**Patch:** Keep unreleased ZIPs in custody; verify outer/member hashes and seals. Record release, acknowledgment, return and lock times separately from Git/platform dates.

[Published source](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/commit/4e292d5ffc72cbe84d86707fc95ff1a72c2c8211)

### FT-P05 · Procedural blinding and private activity

Recorded 2026-12-04. Status: adopted.

**Reason:** Fresh chats or role labels alone do not establish isolated access. Private activity is not a public receipt.

**Patch:** Claim blinding conditionally on frozen human/cast rules; record received material and exposures/deviations. Publish private activity only with specific disclosure authority.

[Published source](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/commit/4e292d5ffc72cbe84d86707fc95ff1a72c2c8211)

### FT-P06 · Blind human relay path

Recorded 2026-12-04. Status: proposed test path; not executed by this documentation update.

**Reason:** The relay human should be able to forward prompts without seeing held key, mapping or interim scores.

**Patch:** Define the human blind dimensions, neutral cards, approved receipts and per-turn exposure records before a new test.

[Published source](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/commit/4e292d5ffc72cbe84d86707fc95ff1a72c2c8211)

### FT-P07 · Synthetic test population

Recorded 2026-12-04. Status: terminology adopted; no population result asserted.

**Reason:** A large collection of synthetic draws does not establish representation of real human demographics.

**Patch:** Use synthetic test population for varied cases/roles/sources/conditions. Freeze draws and report size, diversity, correlations and empirical limits separately.

[Published source](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/commit/4e292d5ffc72cbe84d86707fc95ff1a72c2c8211)

### FT-P08 · Verify the destination transport

Recorded 2026-12-04. Status: delivery failure reported by M; new transport not yet independently demonstrated.

**Reason:** M relayed a fresh-session report: Input ZIP not found in the conversation or workspace. A local download link had not delivered the archive bytes.

**Patch:** Retain the blocked delivery as its original first disposition. Prefer an approved pinned draft route with actual reader access; rehearse destination retrieval with dummy bytes. If unavailable, state the blocker and actually attach the fallback ZIP. Do not silently restart or relabel the frozen attempt.

Evidence: M-provided recipient report; private chat, participant identity and live payload excluded

### FT-P09 · Every cast records its own PR turn

Recorded 2026-12-04. Status: prospective rule; preserves the current frozen attempt.

**Reason:** The turn must be visible without M narrating the private session.

**Patch:** Within authorized write/visibility scope, each cast edits its own current PR turn and preserves a pinned append-only receipt; a read-only cast returns the exact entry for an authorized recorder.

### FT-P10 · Al–Betty loop with multiple readers and judges

Recorded 2026-12-04. Status: prospective protocol; no additional participant launched.

**Reason:** A single fixed subject/judge chain cannot describe multi-reader or multi-judge studies.

**Patch:** Freeze reader/judge aliases, assignments, first-return/score seals and judgment aggregation. Keep other answers/scores outside each participant’s approved first-attempt view.

### FT-P11 · Record patches while they happen

Recorded 2026-12-04. Status: adopted documentation rule.

**Reason:** Unlogged operational corrections can be mistaken for the original method or first result.

**Patch:** Append a dated patch with reason, change, scope, evidence pin, validation and remaining limit. Keep previous entries and first failures; identify superseding corrections explicitly.

## Add the next patch

Append a new ID with date, reason, exact change, affected/frozen scope, evidence
pin, checks actually reproduced and remaining limit. If a check or delivery
failed, preserve that first disposition. State reported results separately
from independent checks. Pin the resulting publication in its PR report and
Nabu; the entry date is not a participant exposure or acknowledgment receipt.
