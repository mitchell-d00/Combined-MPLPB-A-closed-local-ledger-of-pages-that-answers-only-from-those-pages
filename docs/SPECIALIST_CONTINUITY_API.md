# Specialist work API and operation

Last reviewed: 2026-11-23. See [current status and result-to-test index](CURRENT_STATUS.md). Dates and numeric results in historical validation sections retain their original scope; this review is not a rerun or independent certification.

Package role: [how this part fits Combined MPLPB](PACKAGE_GUIDE.md#work-and-receipts). Work continuity and execution receipts preserve observations without creating source authority.

The native `mplpb_work` coordinator preserves task relationships, evolving claims,
failed routes, specialist identities and permission history. It is part of the
Combined MPLPB distribution and uses the Python standard library, including SQLite.
The strict answer engine continues to answer only from eligible source pages.
Work records never become supported answers merely because they survived a handoff.

## Source notes and rule training

Use `source_note_search` with a scoped `search:source_note` grant to rank current, visible source notes. It returns pinned passage candidates and a suggested rule order for inspection. [Note schema and request example](../evaluation/d6/calendar-notes/README.md#read-and-write-source-notes)

A training operator uses `training_replay` with a `training:run` grant and the public fixture and rule inputs. Custodian grants separately authorize `training_evaluate` and `training_sprint`. Use `training_record` with the appropriate creation grant to file a finding or candidate verdict under the task. Training records retain the replay and baseline digests and have no source-support or execution authority. [Training operations and capabilities](../evaluation/d12/coordinator/README.md#let-an-ai-seat-drive-the-same-api)

## Historical relation investigation

The explicit [historical expert path](HISTORICAL_EXPERT_PATH.md) runs three versioned local expert operations through these capability and receipt checks. `mplpb-combined investigate CORPUS "Trace declared relations" --source DOCUMENT-0001` follows explicit IDs and versions inside the selected corpus, then independently verifies each declaration. Its evidence report never promotes expert agreement to a supported answer.

## Try the complete example

```sh
python -m tools.demo_specialist_continuity
python -m unittest tests.test_specialist_continuity -q
```

The demonstration creates an isolated temporary project and four seat contracts.
Instances A, B and C contribute evidence, a challenge and a failed implementation,
then end. A new process reads the successor D's filtered handoff. Reviewer E
revises the inherited premise using the original source and resolves the challenge.
D runs a changed fixture; completion needs its passing execution receipt. Five
instance identities use the same declared model name. There are no provider calls.
The report contains neither capabilities nor a saved private database.

## Bootstrap and credentials

A trusted host initializes the store and registers exact local corpus roots:

```sh
mkdir -p local
umask 077
python -m mplpb_work init local/research-work --corpus studio=examples/studio > local/research-host.json
```

`mplpb-work` is the installed equivalent. `mplpb-combined work ...` also forwards
to this CLI. Initialization returns a host authority credential once. Preserve it
outside model context. Store creation refuses to overwrite an existing database.
The database is created with mode 0600 and a new containing directory with mode
0700 where supported; SQLite journal files follow database permissions.

Submit JSON requests through stdin or an explicit file. Credentials are read from
an explicit JSON credential file or `MPLPB_WORK_TOKEN`, never a command argument:

```sh
python -m mplpb_work request local/research-work --credential-file local/research-host.json --input head-request.json
```

For that request, `head-request.json` contains `{"op":"head"}`. Host credential files
use the `authority_credential` field returned by initialization. A seat assignment
returns a `credential` field, which can be saved in a separate private file and
passed through the same option. The CLI accepts host administration operations;
the HTTP seat API does not.

## Issue a seat from host code

```python
import time
from mplpb_work import WorkStore
from mplpb_work.store import digest

store, authority = WorkStore.create("local/project-work", {"studio": "examples/studio"})
policy = {"projection": "record-visibility-v1", "task_scope": "T1"}
grant = store.assign(
    authority,
    seat="researcher",
    instance="researcher-runtime-1",
    model={"name": "declared-model", "provider": "declared-provider",
           "version": "declared-version", "context_policy_hash": digest(policy)},
    contract={
        "operations": ["create:task", "create:evidence", "create:claim"],
        "tools": [], "scopes": ["T1"], "share_with": [],
        "profile": "internal", "expires_at": time.time() + 3600,
    },
    expected_head=store.head(authority)["hash"],
)
credential = grant["credential"]  # host delivers only this seat's capability
view = store.snapshot(credential)
view = store.put(
    credential, id="T1", kind="task", expected_revision=0,
    payload={"goal": "Investigate a question", "criteria": ["fixture passes"],
             "review_budget": 3, "state": "open", "acceptance": {}},
    dependencies={}, visibility=["researcher"], expected_head=view["head"],
)
```

Each actual assignment uses a fresh instance ID. Reassigning a seat increments its
fencing generation and invalidates the former capability. `continues_work_of`
records a predecessor instance without claiming that the model or runtime is the
same object. Ending or revoking an instance preserves its contributions. Model
metadata and context-policy hashes are declarations; use explicit `unknown` when
a policy hash is unavailable. This is not provider attestation.

Host contracts declare exact operations, versioned tool names, task scopes,
permitted sharing recipients, a serving profile and an expiry. Examples of
operations are `create:claim`, `revise:claim`, `execute`, `transfer` and
`resolve_review`. There is no model-accessible grant operation or wildcard right.
A scope of `*` can be issued deliberately by the host; narrow task scopes are also
supported. Reads still require explicit record visibility.

## Record contracts

Every `put` supplies an ID, kind, complete payload, `dependencies` mapping IDs to
positive integer revisions, explicit `visibility` seats, `expected_revision`, and
the caller's current view `expected_head`. Creation expects revision 0. Updates
append a new revision and preserve all prior versions, authors and timestamps.
Kind/task changes are rejected. Evidence and attempts are immutable; new work gets
a new ID. The `attempt:` namespace is reserved for host execution receipts.

| Kind | Payload and behavior |
| --- | --- |
| Task | `goal`, distinct `criteria`, `review_budget` (1–100), `state` (`open`, `done`, `cancelled`), `acceptance` mapping passing attempt IDs to revisions. Task dependencies form a prerequisite graph. |
| Evidence | `task`, registered `corpus`, `source_id`, `source_hash`, exact body `quote`, retrieval `query`. The existing MPLPB gate checks hashes, lineage, status, profile, depth, delivery restrictions and not-for exclusions. Headings and metadata cannot supply the span. |
| Claim | `task`, `proposition`, `basis` (`observation` or `inference`), `assessment`, `assumptions`, `alternatives`, `revisit_when`. Working support needs pinned evidence/claim dependencies; it does not certify entailment or truth. |
| Attempt | `task`, `method`, `result` (`failed` or `inconclusive` for specialist submissions), `failure`, `retry_when`, `artifact`. Passing attempts are created only by host dispatch/reconciliation, linked to a receipt and exact inputs. |
| Decision | `task`, `choice`, `alternatives`, `reason`, `assessment` (`proposed`, `accepted`, `withdrawn`), `recheck_when`, `failed_attempts` mapping historical unsuccessful attempts to revisions. Failure is contextual evidence, not a successful prerequisite. |
| Action | `task`, `task_revision`, versioned `operation`, JSON `arguments`, `side_effect` (`local`, `external`), `executor_seat`, `state` (`proposed`, `cancelled`), `retry_of` mapping at most one unsuccessful attempt to its revision, `retry_reason`. Inputs go in `dependencies`. |
| Review | `task`, a single pinned claim `target`, declared `target_variable`, `regime`, `finding`, `outcome` (`challenge`, `support`, `inconclusive`, `resolved`), `resolution`. Observations go in `dependencies`. |

The coordinator independently recomputes source support on every snapshot,
handoff, dependency check and dispatch. `supported_under_scope` in a submitted
payload is a requested assessment; it becomes effective only after this check.
The versioned `work-source-status-v1` checker supports unconditional statements
of the form `Subject is/remains [not] available/discontinued/active/inactive/enabled/disabled`.
It requires a complete matching source sentence in a directly pinned evidence
quote, compares the exact subject and polarity, and checks the full cited source
body for opposing status statements. Support requires the full body to stay within
this grammar; surrounding prose may contain unresolved scope. Conditions, assumptions, other language and
claim-only dependency chains yield `needs_recheck`; an explicit opposing status
yields `contested`. Neither a support vote nor challenge resolution bypasses this
check. Dependent decisions, actions and completions then require rechecking.
Existing ledger events remain intact and are re-evaluated without migration.
Each visible claim includes a `support_check` version and effective status.

This finite check does not establish general semantic entailment or factual truth,
and does not search unrelated or uncited pages for contradictions. New languages
and inference rules require explicit checker extensions and adversarial tests.
Unsupported inferences remain proposals rather than executable premises.

A claim's working assessment can be `proposed`, `supported_under_scope`,
`contested`, `withdrawn` or `needs_recheck`. There is no terminal `true` state.
The store computes an **effective status** separately from the specialist's
assessment. Challenges remain live across claim revisions until an authorized
reviewer resolves them with current source evidence. A stale resolution reopens
the problem. A claim owner cannot erase or redirect another review.

All source/prerequisite revisions are checked. Changes propagate through the graph
as `needs_recheck`, including receipt-backed task completion. A changed task
revision prevents an old action or old passing receipt from satisfying the new
contract. The original quote and old claim remain recoverable for authorized
readers even if their current source is stale.

A completion write must preserve the preceding task contract: goal, review budget,
criterion set and input dependency revisions. An old receipt cannot justify a
same-write substitution or removal of requirements. Reordering identical criteria
is allowed. To change the contract, revise the task while open, then obtain fresh
execution evidence before completing it. See the [completion audit](../evaluation/no-unverified-promotion/README.md).

Review creations and substantive revisions consume the task's declared budget.
Resolving a live challenge does not spend another review round. Shared provenance
roots and exact source-span fingerprints are recorded separately: a different span
from one source can be new information without being an independent source. Copies
do not acquire independent corroboration. `discrimination` remains `unmeasured`;
no mutual-information stopping theorem or general review effectiveness is claimed.

## Views, transfer and handoff

`snapshot(credential)` and `handoff(credential)` rebuild the current permitted view.
Both return working records, authorized histories, the current instance/contract,
computed statuses, a seat-specific head, and `next_actions`. Private content,
identifiers, event counts, credentials, hidden history versions and redaction
markers are absent. Reference visibility is checked recursively so public wrappers
cannot expose an otherwise withheld dependency. Serving-profile restrictions also
apply to historical evidence and derivative records.

A store-wide host head protects administrative operations. A seat head covers its
visible work and contract, so an unrelated private note does not reveal a changed
global sequence or spuriously conflict with that seat's next write. Eligibility
and blocked-action status can change when relevant conditions change; this is not
a claim of eliminating every timing or availability side channel.

`transfer` requires the `transfer` right, an allowed `share_with` recipient, the
current head/revision and `include_history=True`. It explicitly discloses the entire
record history. Dependencies must be transferred first. A new record cannot widen
its source visibility or share outside its author's host-granted recipients.
Dispatched actions cannot be rewritten or transferred. Transfer changes a revision,
so dependents conservatively require rechecking.

## Host adapters and action execution

Host code registers an operation; a specialist cannot register arbitrary Python,
shell commands, network clients or an execution adapter through the API:

```python
def run_fixture(request):
    # Use this key for any downstream service that supports idempotent requests.
    key = request["idempotency_key"]
    arguments = request["action"]["payload"]["arguments"]
    # Validate arguments against this adapter's own fixed contract.
    return {"result": "passed", "validation": {"fixture passes": True},
            "artifact": "fixed fixture completed"}

store.executors["fixture.run.v1"] = {"run": run_fixture, "side_effect": "local"}
```

A bare callable is a local-effect adapter. External-effect adapters must declare
`side_effect="external"`; an action cannot downgrade that declaration. Hosts must
bind versioned operation names to reviewed implementations and preserve their
configuration. This coordinator does not automatically verify a tool's code or
make its result true.

`execute` takes the seat credential, action ID, revision and current view head. It
checks the active instance/fence, expiry, scope, tool right, task revision,
prerequisites, challenges, source eligibility and available adapter. It reserves a
durable execution receipt, then rechecks immediately at the dispatch boundary.
The adapter receives a copy of the permitted context, the exact action and an
idempotency key. Its result records a passing, failing or inconclusive attempt,
validation results and an artifact digest. Only passing host validations covering
every criterion can complete a task.

A crash or uncertain exception leaves an `indeterminate` outcome; it is never
silently retried or reported as successful. Another action cannot bypass an
unresolved run of the same task/operation. A failed route needs an explicit
`retry_of`, a reason, and changed arguments, input pins or task constraints.
The latest unsuccessful attempt is linked; unchanged historical failed routes
remain blocked. A host operator can `reconcile` an uncertain receipt after checking
external state, recording the reason and validation. Earlier uncertainty remains
in history. The operator must not reconcile a still-running external operation as
if its outcome were known.

SQLite cannot make a remote side effect atomic. A trusted external adapter must
honor idempotency where available and handle its own external conditions. A source
file may also change immediately after a byte check; the receipt preserves the
checked pins, and later reads re-evaluate freshness. No filesystem-wide lock or
remote exactly-once execution guarantee is claimed.

## Dedicated local HTTP seat API

```sh
python tools/ledger_ui.py --work-store local/research-work --port 8767
```

This opt-in mode serves **only** `POST /api/work`. Normal UI, query, page, state and
history routes are unavailable there, so source inspection cannot bypass the work
projection. The ordinary UI runs separately without `--work-store`. Work mode keeps
existing loopback Host/origin and JSON request-size checks. It creates no store
implicitly and requires `Authorization: Bearer <seat capability>` on every request.
For example, the JSON body `{"op":"handoff"}` returns the caller's current view.

HTTP supports `snapshot`, `handoff`, `put`, `transfer`, `end` and `execute` only.
Issuing/revoking grants, audit/checkpoint access and reconciliation remain host
operations. The command above has no registered execution adapters; its actions
remain blocked until a host application mounts a `WorkStore` with reviewed adapters
through `App(work_store=store)` and `handler(app)`. The CLI does not import arbitrary
adapter symbols from untrusted requests.

## Trust and storage boundaries

Permissions are enforced at this trusted coordinator's API boundary. Restricted
specialists must receive only their capability and projected work, with no direct
access to the database, authority credential, unrestricted corpus readers, another
seat's token, or host Python/OS execution. A process with unrestricted filesystem
access can bypass an API; this package is not an operating-system sandbox or an
AI-provider isolation service. Model memory, shared provider buffers and deliberate
semantic disclosure beyond this API are outside its enforcement boundary.

Store directories contain a private SQLite database and transaction journals. Back
up a coherent store using SQLite's backup facilities. Keep a host `audit` checkpoint
(`seq`, `hash`) independently if rollback detection matters. Every API operation
checks the chain against the local head; `audit(authority, checkpoint)` also checks
an independently retained historical head. Rewriting both the database and every
trusted checkpoint defeats a local hash chain. Hashes do not authenticate source
truth or authorship.

This release supplies a native coordinator, CLI and dedicated local API. There is
no hosted-browser work-store UI, hosted specialist service or AI-provider scheduler.
The five-instance demonstration validates deterministic work recovery and guards;
[the research model](SPECIALIST_CONTINUITY.md) retains the separate experiments
needed to assess real specialist usefulness.

> Update 2026-11-16: The [public 52-case evidence suite](PUBLIC_EVIDENCE_TESTS.md) and [bounded expert relation path](HISTORICAL_EXPERT_PATH.md) document the current update. Prior dated measurements and preserved historical sources retain their original scope; this note does not rerun or revise them.

Update 2026-11-16: See [scoped evidence extensions](SCOPED_EVIDENCE_EXTENSIONS.md) for exact source-field routing, correction windows, distinct event nodes, bounded quoted exploration, and non-authoritative receipt/operator-effort fields. These extensions preserve source eligibility and candidate/assisted support boundaries.

## Host-only operational observations and local storage

`record_external_receipt(authority, receipt=EXECUTION_ID, kind=KIND, artifact=TEXT,
expected_head=HEAD, predecessor=ID)` checks STORE→DISPATCH→DELIVERY→READ→ACK→COMPLETION
predecessors from the same execution. Legacy standalone READ/ACK remain explicitly
unchained. These are host observations and cannot supply claim support or satisfy
task acceptance. Optional `local_artifact=RELATIVE_PATH` and
`expected_artifact_sha256=RAW_HEX` on STORE inspect a bounded real regular file
beneath the private work directory's artifacts folder.

`verify_storage_receipt(authority, receipt_id=ID)` is a read-only, host-only byte
recheck, returning intact/changed/unavailable without adding an event. Both methods
remain outside seat RPC permissions. No delivery, human reading, completion or
external-world truth follows from byte equality; see the [native workflow and
filesystem bounds](SOLO_RESEARCH_WORKFLOW.md#check-an-actual-locally-stored-artifact).

### Current saved-output readiness

The host can request a fresh readiness report for a specific execution receipt
and its checked local STORE receipt. Supply the two IDs and a host credential
through the native CLI.

```sh
python -m mplpb_work request WORK_DIR --credential-file HOST_CREDENTIAL.json --input REQUEST.json
```

```json
{
  "op": "current_output_report",
  "execution_receipt_id": "EXECUTION_ID",
  "storage_receipt_id": "STORE_ID"
}
```

The request reaches `mplpb_work.api.request` with host operations enabled, then
`WorkStore.current_output_report` and the packaged Mnemosyne verifier. The
same operation is available through the native API with a host credential.
Seat RPC excludes it. The request accepts only the operation and the two IDs.

A new passing execution retains its execution profile. When the host records a
checked STORE for it, the event binds the execution, task and action revisions,
saved input pins, logical workspace, relative output path and raw file SHA-256.
The execution's own artifact hash continues to identify the adapter's artifact
description. Older STOREs without the binding remain historical and return
`unverified`. Existing raw-file-only checks remain available through
`verify_storage_receipt`.

The report checks the bound artifact beneath the store's `artifacts` directory
using the native regular-file inspector and its 8 MiB limit. Work records and
their prerequisites are resolved by saved revision. Current eligibility uses
the execution's saved profile. One direct open-to-done transition can retain
readiness when it accepts this execution and preserves the goal, criteria,
review budget and required inputs. Later task-contract changes withhold
readiness.

The response schema `mnemosyne-current-output-v1` includes workspace and receipt
IDs, an observation time in Unix seconds, the historical execution outcome,
the saved profile, and the checked file and support pins when available.
`ready` means the saved bytes and required records matched at this observation.
`withheld` reports a failed check with reason codes such as
`output_unavailable`, `output_digest_mismatch`, or `support_revision_changed`.
`unverified` indicates missing or unsupported readiness binding metadata.
The host can request another fresh check. Reporting appends no events and
leaves the historical outcome intact. Delivery, human reading, semantic truth
and future readiness require their own evidence.
