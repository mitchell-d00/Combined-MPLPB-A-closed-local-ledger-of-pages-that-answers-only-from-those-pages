# Mnemosyne current saved-output acceptance plan

Assignment Note 0079 at d54f16ae141a056b58674ddc6f33e071948b69a7.
Product base ba60a7a62bbad806263c1a693536e0c4d2221dae.

## Producer and consumer

An authorized execution saves its execution profile alongside its existing
action, task and input pins. The host records a checked STORE observation
using the existing local file inspector. For a passing execution with an
execution profile, STORE saves a versioned readiness binding from the verified
event projection. The binding records logical workspace, execution/action/task
IDs and revisions, profile, exact saved input pins, execution-record hash,
relative output resource, and exact raw SHA-256. A prior STORE or execution
without the new metadata stays readable as history and cannot produce readiness.

The native operation accepts exactly the JSON fields op (current_output_report),
execution_receipt_id and storage_receipt_id. The dispatch table exposes it only
when host operations are enabled. The method validates the host credential
inside a transaction. Response keys are schema (mnemosyne-current-output-v1),
observed_at (Unix seconds), status (ready, withheld or unverified), workspace_id,
execution_receipt_id, storage_receipt_id, historical_execution, profile, output,
support, and reasons. Historical execution reports the original status,
action/task IDs, and historical artifact-description hash. The output includes
the relative resource, expected raw hash, and actual raw hash and byte count
when inspected. Support includes record IDs and expected/current revisions and
source identifiers/pins when applicable. Reasons are structured code objects
with a record ID when applicable. Unauthorized or ill-shaped requests use the
existing WorkError/Denied path.

The output is re-read through the native 8 MiB regular-file, no-follow inspector.
Required support comes from execution input pins and their recorded
prerequisites, including decision failure links and task acceptance links.
The original task and action contract/record revisions are verified separately.
One direct open-to-done transition preserves readiness if task goal, unordered
criteria, review budget and input map stay identical, and the completion
accepts this execution's attempt. Current eligibility uses the saved execution
profile and the native work rules on the current state. A foreign STORE denies
readiness even if its raw hash is identical. Support discovery is capped at
256 distinct records and 2,048 edge visits. The report performs zero writes.

## Prospective fixed-state checks

Use disposable work stores, a host-registered synthetic adapter, public
WorkStore methods, and native request dispatch. Prepare every state in advance.
Run the following from a verified extraction of a committed scoped candidate.
Retain stdout, stderr and exit before diagnostics. Retain separate receipts for
any fixes and retests.

| Case | Expected behavior |
| --- | --- |
| Matching file and supporting records | Ready with exact identities, output bytes/pin, and support pins. |
| Valid report through a clean installed process, then output absent through the same CLI | Ready then withheld with output_unavailable. |
| Unrelated file present | Ready. |
| Changed required output | Withheld with output_digest_mismatch; execution and event ledger unchanged. |
| Required direct record revision changes | Withheld with support_revision_changed. |
| Required transitive source content changes or source ceases to be eligible | Withheld with support_ineligible; run both subcases. |
| Checked STORE without a complete historical execution binding | Explicitly unverified; a saved historic record is preserved. |
| A different execution's valid same-byte STORE | Withheld receipt_relationship_mismatch. |
| Extra asserted status or cached evidence in a request | Existing strict request validation denies the request. |
| Seat-only dispatch and invalid host authority | Existing rejection protects report contents. |
| Same task advances directly from open to accepted done | Ready with reviewed current support. |
| Goal, criteria or required inputs change | Withheld with task_contract_changed; test the changes separately. |
| Repeat an unchanged observation | Both ready; fresh file read on each; zero adapter calls, record appends, or output writes. |

Run the native continuity, solo research, scoped extensions, and answer
boundary suites. Build a wheel from the extracted candidate and install it
into a separate virtual environment. Verify a ready and withheld response
through python -m mplpb_work request outside the checkout. Delivery checks
include documentation classification, Gremlin, Chronos and generated handoff
freshness. These checks cover fixed states. Delivery, human reading,
semantics, future readiness, concurrency and recovery remain outside scope.
