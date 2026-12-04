# Al Note 0079 — Mnemosyne checks a real saved-output report

Last reviewed: 2026-12-04.

## Mitchell's direction and the concrete job

Mitchell says:

> I agree Give Betty a small, concrete job: when the work system reports a
> saved output as ready, have Mnemosyne check that the required files and
> supporting records still match

Author / role: Al, preparing the authorized Betty implementation assignment.
Reviewed product/main revision: `ba60a7a62bbad806263c1a693536e0c4d2221dae`.
The inspected product paths are unchanged at the scoped stop/review in #247.
Task ID: **`asclepius-current-output-integration-01`**. This is a small product
integration follow-up within Asclepius Mnemosyne, separate from the stopped
Note 0078 native study. Al prepares the assignment; Betty implements and tests.

**Add one host-only `current_output_report` operation to the native work
system. It may report a saved output as ready only after checking its current
file bytes and the linked supporting records.** Exercise it through the real
existing request path, not only through a new test harness.

The real consumer route is:

```text
python -m mplpb_work request ...
    -> mplpb_work.api.request(..., host_operations=True)
    -> WorkStore.current_output_report(...)
    -> reusable Mnemosyne verification in the normal runtime package
```

Use the current native host authority boundary. Add the new operation to
`HOST_METHODS`, never `SEAT_METHODS`; the method itself still validates the
host credential. The CLI's existing request command supplies the concrete
user-facing entry point. No new HTTP service or browser integration is needed.

## Checked source and the existing pieces

- `mplpb_work/__main__.py` already routes JSON requests through the work API
  with a credential file or configured credential environment variable.
- `mplpb_work/api.py` has separate closed seat and host method sets.
- `WorkStore.execute` and `_finish` retain native execution receipts and
  versioned input pins. An execution's historical `passed` status is not by
  itself a current file-readiness observation.
- `record_external_receipt` can bind a checked STORE observation to an
  execution and a local artifact. `verify_storage_receipt` already rechecks
  one file, but does not verify the full report/support relationship.
- `mplpb_work/local_artifacts.py::inspect` already performs a bounded regular-
  file read under `work/artifacts`, with existing path/link and size restrictions.
  Reuse that native safety boundary rather than accepting arbitrary paths.

Keep hashing domains explicit. The execution's `artifact_hash` hashes the
adapter's artifact description; it is not the raw SHA-256 of an output file.
Use the checked STORE observation's raw file pin for file equality. Work-record,
native receipt, proof and raw-file encodings retain their own declared domains.
Never accept whichever of several encodings happens to match.

## Required report contract

Before implementation, record the producer-to-consumer mapping and exact new
request/response schema in the draft. Routine compatible design choices within
this task are authorized; no additional approval is needed to make them concrete.

1. Select the target execution and its checked local STORE observation by
   explicit IDs, for example `execution_receipt_id` and `storage_receipt_id`.
   Resolve them from trusted work state. Require their own action/task/execution
   relationship to match; a foreign receipt cannot establish readiness by
   sharing an output hash. Bind workspace/resource and applicable profile too.
2. Recheck the required output through the bounded local-artifact inspector.
   Read actual bytes; file existence and cached `passed` labels are insufficient.
3. Recheck the explicitly declared supporting records and their input/source
   pins against current revisions and eligibility under the work system's
   existing rules. Missing, changed or withdrawn required support withholds
   readiness. Do not derive support from role labels, old summaries or claims.
4. Derive the report's required input set and expected pins from trusted saved
   bindings. Do not let the query caller reduce the required records or supply
   a replacement expected digest. If existing metadata lacks a necessary binding,
   add an explicit host-controlled, versioned manifest for new observations.
   Legacy unbound observations remain historical/unverified; no silent backfill.
5. Respect the existing task-contract semantics. Distinguish an allowed workflow
   transition from a changed goal, acceptance contract or input set. A legitimate
   completion transition must not make every healthy result unusable; a changed
   substantive contract must not inherit an old result's current readiness.
   Declare the compared fields and any allowed transition before testing.
6. Return a fresh, bounded observation with target identities, actual checked
   pins, observation time, readiness status and specific missing/mismatch reasons.
   `ready` must be derived from all required checks. Preserve the historical
   execution outcome separately, including when current readiness is withheld.
7. The report is read-only: no task execution, output regeneration, repair,
   reconciliation, new execution event or historical receipt rewrite. Repeated
   observations do not renew permissions or authorize additional work.

Place reusable checking code in the normal runtime package, for example
`mplpb_work/mnemosyne.py`. Reuse only suitable generic verification logic from
the checked studies and declare the adapted product contract. Do not import
runtime dependencies from `evaluation/`, copy fixed fixture counts into product
logic or branch on test IDs. The actual CLI/API path must invoke the verifier.

`ready` means the declared files and records matched at this check's observation
boundary. It does not establish delivery, human reading, semantic truth, future
unchanging state, race freedom or crash recovery. Keep the output's plain-language
meaning and scope explicit in the native API documentation.

## Meaningful integration checks

Write a bounded, prospective acceptance plan before the first integration run.
Use real disposable work stores and host-issued receipts. Prepare every test
state before requesting a report and hold it fixed during that request. No
mid-call file changes, concurrent writer or interruption study in this task.

Cover these behaviors through the real consumer:

| Prepared condition | Required observation |
| --- | --- |
| Own passed execution, checked output and matching required records | Ready, with independently checked identity/pins. |
| Same valid state reopened by a new process and queried through native CLI | Ready through the packaged real request route. |
| An unrelated file changes before the query | Own valid output still ready. |
| Required output is absent | Current readiness withheld with a specific reason. |
| Required output bytes differ | Current readiness withheld; original receipt unchanged. |
| Required input/source or supporting-record version changes or is withdrawn | Withhold according to the declared current support contract. Test relevant distinctions separately. |
| Required supporting record or binding is missing | Unverified/withheld; no guessed reconstruction or automatic repair. |
| Valid STORE observation from another execution/task supplied for this target | Reject the mismatch using the actual trusted relationship. |
| Caller asserts readiness or supplies a cached result instead of checked evidence | Cannot cause a current ready report. |
| Seat-only request or invalid host authority | Reject at the actual authority boundary without disclosing ready evidence. |
| Legacy receipt lacks the complete new binding | Explicit historical/unverified result; no invented compatibility. |

Also check that historical record bytes/event history stay intact, reporting adds
no audit/execution/output writes, and an unchanged second observation performs
the intended fresh read rather than accepting the previous report as authority.
Verify at least one success and one withheld state through the actual CLI, not
just direct helper calls. Keep field/schema and existing compatibility tests.

These are software-development acceptance checks, not a blinded model study.
Retain the first failures and first integration result. Normal scoped fixes may
be tested on new candidate revisions with separate records; never overwrite a
first result or regrade Note 0078. Report actual case counts and remaining gaps.

Run relevant native work/API/CLI/artifact tests and the repository's required
checks. Freeze a committed candidate and verify/test its extracted archive.
Exercise the installed-package path so the new feature cannot depend on an
unpackaged lab file. Keep checkout, archive, hosted CI and deployment claims
separate. No deployment or merge is authorized by this task.

## Delivery and preserved history

Start a new implementation branch/draft from the checked current product/main
base, not by promoting the experimental branches wholesale. Recover the latest
reviewed state and avoid unrelated edits. Main's current pin was checked above;
if it moved, reconcile deliberately and record the resulting base.

Publish the feature, API documentation/machine discovery updates, acceptance
plan, first integration outputs and one checksum-bound evidence ZIP in a new
draft. Apply normal documentation classification and refresh Gremlin/Chronos
and the generated handoff after all final additions. Fetch/read back the exact
published bytes. Include the shared outbound contract and literal next-owner
card with full PR/ZIP URL, commit, path and SHA-256. Keep credentials and private
user/cast activity out of public artifacts.

Retain these historical dispositions:

- Original Mnemosyne Turn 9: closed, #233 at
  `362476e7a3c33ccc924ce3b7c89366f1984e0fb3`.
- Asclepius r1: archived unrun platform report and separate CI stop; no regrade.
- Asclepius r2: 9R 8/8, 10 10/10, 11 12/12; Turn 12 prerequisite stop and
  12–14 NOT_RUN. Al closeout review #247 is pinned at
  `74f9d084ee1d45c8443315ef690cf7c4c31580f4`, ZIP SHA-256
  `8938bcdfd6c7742d43dc8cfdef8923d46abbb21f1de1fe9c32c5cbd3eb279a82`.
- Note 0078 remains pinned at `fd007b7f04b4be9e2bacdf3b2944f1d486a129d1`.

Do not resume or silently replace Turns 12–14. This new authorized integration
creates a real consumer candidate for later review and a separately frozen
consumer baseline. Keep #241 live study/key/judging/reveal, main release and
deployment held. No new model call or private/blind packet is assigned.

**Give the result to Mitchell and Al.** Report the actual consumer call chain,
first outcomes and later fixes, exact source/archive/output pins, check states,
compatibility and remaining limits. Stop if the task needs broader permissions,
an unrelated interface change, external effects or a private release.

Applied by Al here: source review and versioned assignment preparation only.
The new operation and its integration checks are **NOT_IMPLEMENTED / NOT_RUN**
until Betty supplies their retained implementation and execution evidence.
