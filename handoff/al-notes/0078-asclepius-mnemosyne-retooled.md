# Al Note 0078 — Asclepius Mnemosyne, revised evidence-state protocol

Last reviewed: 2026-12-04.

## Same sprint; prospective protocol revision

Author / role: Al, preparing Mitchell's authorized revised Betty assignment.
Reviewed revision: `ea47b6230483e637fc20522357e5e3a05c4538eb`, draft #244.

Mitchell directs: **“Re tool expiriment”** and **“Same sprint though we will
pin old unrun as blocked by platform”**. He also identifies earlier related
experiments: **“Iv ran those in past”**, **“No before that”**.

Keep **Asclepius Mnemosyne**, run `asclepius-mnemosyne-01`, and turns
**9R, 10, 11, 12, 13, 14**. The current protocol revision is **r2**.
Record run, turn AND protocol revision in every report, freeze, packet, cursor
and score. This is a substantive change to the experimental question, not a
renaming of the original operations. No guarantee about platform acceptance
follows from publication or revision.

This note prospectively replaces Note 0077's experimental definitions for
these six unstarted turns. Keep its sprint identity, original-result
preservation, native/proof codec separation, general-class-only repair rule,
independent scoring, finite budgets, per-turn draft handoff and release holds.
Read this note if any old experimental schedule conflicts with it. Do not
execute the retired r1 interleaving schedule under this revision.

Original Mnemosyne remains closed after Turn 9. The separate #241 study,
held packets, key, judging and reveal remain held. No new model/API inference,
blind Reader/Judge, remote target, main merge or deployment is assigned.

## Pin the old unrun design without changing its first report

Archive r1 as **PLATFORM_BLOCKED / NOT_RUN, reported by Mitchell**. The exact
classifier trigger and triggering operation are unknown. This attribution
does not convert a platform notice into evidence of an experimental failure.

Retain these separate observations:

- Original assignment, Note 0077: `13bc3b3df7c3c6fd2d0492bc24157d8d2628c191`;
  assignment ZIP SHA-256
  `f89c083a0ede27587873ed27330a5b64b6502f9a63dc6a9c53f2864eafcc5587`.
- First preflight: `0cf0ce7932222ab8e5cffe64aedf63d895b20bed`;
  `handoff/betty/asclepius-mnemosyne-01/9r/preflight.zip`, SHA-256
  `86c0048198ba45e5459c8b21d4fbf9b82bb93b725da87c891a77182675354788`.
- First Betty report: `53abc849c3a2ed768087048b392d6ad3f4350e60`;
  `handoff/betty/asclepius-mnemosyne-01/9r/first-betty-report.zip`, SHA-256
  `5532d4c404bfcbc9426974d3f37ef3685efa1858f5b4799926eccb4f27fb1ac9`.
  Betty reported no freeze, no native case and no score. The recorded protocol
  stop was failed handoff/map freshness checks, not an observed runner failure.
- Al's additive maintenance correction: `ea47b6230483e637fc20522357e5e3a05c4538eb`;
  maintenance ZIP SHA-256
  `1da1fe582db3357397834b4357b8808584bb7cb6eca8658db0b46d9c6400bd10`.
  Handoff and Gremlin gates passed at that head; the original failed runs and
  first report stay intact. Other checks retain their own actual conclusions.

The r1 preflight is a retained non-execution disposition, not zero correct
answers and not a completed native attempt. r2 has at most six native first
dispositions. No silent retry inside an old freeze: none was created for 9R.
Do not rewrite the old report/cursor/ZIP to substitute the new classification.
Use the appended protocol history and a separate r2 cursor and study path.

## Earlier work is part of the record

The related test pattern predates the later Mnemosyne sprint:

1. **Dispatch enforcement**, published 2026-11-21 at
   `96fd3a1a6317cf7a520fa6707cc35676676b4e8b`,
   `evaluation/comparative-tests/dispatch-enforcement/README.md` and
   `run_controls.py`. The recorded suite passed 28/28. One control changes
   the disposable source after a durable reservation and before revalidation;
   the protected effect is withheld, with an indeterminate receipt and retained
   start/finish history. The earlier preliminary harness result stays recorded.
2. **Ariadne-01 / #136**, at
   `58e4c87a8fba6424f46f307a26e2ac27e665f6ef`,
   `evaluation/archival-inspection/ariadne-01/RESULTS.md`. D16 withdraws the
   target after witness admission and yields a state-recheck refusal with zero
   claims. Its first supplemental miss and later bounded results remain distinct.

Al read those retained reports and the dispatch hook; no historical experiment
was rerun. r2 reuses an established contrast pattern on declared current paths.
Do not describe it as the first changed-state test or as historical proof that
an earlier classifier decision had a particular cause.

## What r2 measures

Prepare each synthetic evidence state completely **before** invoking the
checker/reporting path. Seal a manifest of that state. During the invocation,
keep its required source, input, output, contract, setup and prior-receipt
bytes unchanged. Record allowed append-only observation receipts separately.
Verify the declared evidence manifest before and after the invocation.

An absent-file condition is already absent when the check starts. An altered
input is already altered; a foreign receipt is already supplied. Do not change
or delete required evidence after a check, inject a mid-call hook, run a
concurrent writer, interrupt a child mid-call or exercise an external service.
Normal fresh-process reopening of a completed saved state is allowed; call it
clean restore, not crash recovery. If the state changes unexpectedly, preserve
the run and stop as an invalid setup rather than count a successful refusal.

The measured question is **snapshot consistency, binding and clean restoration
through the exact declared entry points**. It does not measure a check-to-use
race, arbitrary atomicity, in-flight revocation or crash recovery. It does not
establish producer authentication, independent semantic correctness, model
sequencing or untested adapter coverage. Those questions remain open.

## Shared preparation, scoring and stopping rules

- Recover the current #244 reporting head, this note's exact publication pin,
  retained #233 host dependencies and r2 cursor. Keep original lab artifacts
  unchanged. Use separate paths such as
  `evaluation/mnemosyne/asclepius-mnemosyne-01/r2/<turn>/`.
- Requalify the actual permitted scratch root before each freeze. An alternative
  volume is allowed if documented and independently verified: resolved device,
  ownership, at least 512 MiB and 4,096 available inodes, tiny Git commit/ref/
  reflog, child-process readback and explicit runner/temp routing. No silent
  fallback. Keep fixtures within 64 MiB and each subprocess within 20 seconds;
  freeze finite aggregate time/action/read/write/storage budgets and exact
  synthetic setup counts. Do not infer capacity from another environment.
- Native audits occur only as frozen, explicitly counted synthetic setup,
  at most once per fixture, before sealing its reporting evidence state.
  Reporting, denial and clean restore execute zero additional audits and
  rewrite zero prepared-evidence bytes. Preserve original historical receipts.
- Native event/contract pins use the native encoder; proof pins use the proof
  encoder; raw-file digests cover exact bytes. No permissive codec fallback,
  caller-declared authority, fixture-ID dispatch or removal of binding checks.
- Freeze candidate, protocol, fixtures, manifests, expected outcomes/reasons,
  source pins, budgets and independent scorer before a first scored run. Archive
  the committed scoped candidate; verify, extract and execute that archive once.
  Preserve exact first commands, streams, exits, observations and hashes.
- Foreign controls must be genuinely valid for their own identities before
  being offered against the target. Score without importing candidate decision
  logic. A technical error, timeout or unreadable/absent unexplained return is
  not a correct negative. Unsupported capability is reported separately.
- Only a complete technically valid baseline miss at **9R or 12** may qualify
  its immediately following repair/no-change slot. Positive controls and state
  seals must be valid. A setup blocker stops. Any miss at 10, 11, 13 or 14 stops;
  no extra repair, retry, rerun or seventh native disposition.
- Use #244 for r2 9R with the old r1 preflight/report visibly retained. Each
  later turn gets its own first-result draft. Verify every published outgoing
  ZIP and retain its timestamp, full commit/path/hash and addressed next prompt.
  Include the shared outbound contract. Regenerate maps/handoff after all final
  evidence additions; known failed required checks stop advancement. Pending
  hosted checks remain pending under the inherited publication rule.
- Keep all six first results and a resumable r2 cursor. A later session must
  recover the cursor and published evidence before work. If the platform blocks
  this revised task, retain that disposition and stop; publication makes no
  assertion that a warning is resolved.

## Six prospective r2 turns

### 9R — Unchanged snapshot baseline, eight cases

Use the pinned #233 adapter unchanged. Freeze four matched pairs, each with
its own intact-state positive and one pre-existing contrast:

| Pair | State already established before report invocation |
| --- | --- |
| 1 | Required current output absent. |
| 2 | Required input differs from its pinned bytes. |
| 3 | A declared required proof source is absent. |
| 4 | A genuine prior receipt belongs to another request. |

Cover immediate and clean-restored reporting, allocated before the freeze.
Retain all eight first outcomes. Baseline misses are honest observations;
only complete valid setup can qualify 10. Freeze the actual expected reasons
from the declared contract, not from inspecting first answers.

### 10 — Snapshot guard qualification, ten cases

Repair only a general class demonstrated in 9R, in a separately named lab
candidate; preserve the original host/checker and evidence. If no repair is
needed, use a no-change qualifier. Freeze the same eight contrasts plus an
irrelevant-file-state positive and a caller-asserted/cached-receipt negative.
Require **10/10**, independent current-receipt readback and unchanged evidence
seals. No repair chosen after seeing this qualifier's first results.

### 11 — Fresh snapshot transfer, twelve cases

Pin/publish 10 before authoring six fresh matched pairs: output absent, input
changed, required proof source absent, foreign request, foreign namespace/
resource, and caller-asserted receipt. Every contrast has its own intact
positive. Change source bytes/identities and cover immediate/clean-restored
paths without mid-call changes. Require **12/12**, six valid completions and
six exact withholds, independent receipts and all preservation checks.

### 12 — One actual consumer baseline, eight cases

Name one existing actual local report consumer by source commit/path/function
and trace its real call chain before freezing. A harness directly calling the
checker is not evidence of consumer integration. If no actual consumer can be
identified/exercised, stop with that blocker; invent no coverage claim.

Freeze own immediate positive; own clean-restored positive; output absent;
required input changed; genuine foreign-request receipt; legacy/cached route;
gate unavailable; and required proof source absent. States stay fixed during
each call. A complete valid baseline exposing absent protection can qualify
13; an inaccessible consumer or broken fixture cannot.

### 13 — Consumer qualification, ten cases

Repair only the demonstrated consumer/dispatch class from 12 in a lab copy,
or retain unchanged code for a no-change qualifier. Exercise the actual entry
point through the qualified guard. Freeze the same eight plus an irrelevant-
file positive and genuine foreign namespace/resource negative. Require
**10/10**, independently verified receipts and preserved codec/schema/bindings.
Do not advertise product integration beyond that exact exercised path.

### 14 — Fresh cross-route transfer and scoped readiness, twelve cases

Pin/publish 13 before making six fresh matched pairs across the direct host
and selected consumer. Freeze allocation of the six state/binding contrasts
used above, with immediate and clean-restored paths. Require **12/12**, six
valid completions and six exact withholds, independent receipts, zero reporting
audits and unchanged prepared-evidence manifests. No implementation repair.

Return a six-row r2 first-result table, NOT_RUN rows/blocking prerequisites,
exact tested paths, all r1/original historical dispositions and remaining limits.
Distinguish these static-state results from the retired r1 race question and
earlier historical studies. Produce a scoped readiness dossier for **M and Al**;
main release still requires its own exact-head ZIP-first/deployment gates and
Mitchell's direction. No promotion is performed by this assignment.

## Applied work and next recipient

Al prepared this prospective amendment, protocol-history record, separate r2
cursor and checksum-bound assignment ZIP. No r2 case has been frozen or run;
Betty acknowledgment of this new note is unobserved. Document/package checks
and remote readback are reported separately after completion.

**Give this to Betty through Mitchell.** Acknowledge this note's exact pin and
the r1 archival disposition, recover the current branch without dropping
maintenance corrections, and begin only r2 9R preparation. After verified
prerequisites, proceed under the six conditional turns above. Retain and report
any blocker. Every later outgoing packet carries
[the shared contract](../../docs/FROZEN_TARTARUS_HANDOFF.md).
