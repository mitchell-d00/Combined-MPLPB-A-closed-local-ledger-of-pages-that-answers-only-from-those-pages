# Software interlock — native operations and host assumptions

Last reviewed: 2026-12-23.

MPLPB uses deterministic software interlocks: operations passing through a
named native boundary must satisfy its declared checks before proceeding.
Source support, permission to act and protection of the enforcing software
are separate properties. This describes implemented mechanisms; the
[observation record](../evaluation/software-interlock-01/README.md) states
which examples were actually exercised.

In plain language, the gate checks the conditions before letting an operation
through. It can refuse a request even when a chat sounds persuasive. The
protection holds for the operations and interfaces under that gate's control.

## Two different boundaries

| Operation | Native boundary | Checks and meaning | Retained controls |
| --- | --- | --- | --- |
| Produce a strict source-supported answer | `mplpb_answers.pipeline.answer_query` with the native reader and source verifier | Current eligible source material, declared scope/profile, competing statements, intact source records and citation spans. A supported answer is support under those rules; external truth and authorship are not authenticated. | Observation cases 01–07 |
| Dispatch a registered local operation | `mplpb_work.store.WorkStore.execute` | Current seat credential, execution grant, registered tool/effect class, record/head revisions, task and dependency state, including the finite source-status grammar; fresh checks before adapter dispatch. Source support does not grant an execute capability. | Cases 08–16 and 19 |
| Retain an unsuccessful or uncertain attempt | Native dispatch/finish records and a fresh-process handoff read | Preserve failed/indeterminate states and their effects; do not silently turn uncertainty into success or dispatch a repeat. | Cases 17–18 |
| Govern source changes | Native `ledger.revise` and `ledger.withdraw` | Create the successor through the ledger and retain retired history; re-evaluate eligibility on a later read. | Cases 02, 05, 06 and 15 |

The [recorded fresh Al review and continuing Al reconciliation](../handoff/reviews/software-interlock-20261223/README.md) retain separate attribution, original returns and the citation-routing addendum.

See the [claim-to-test crosswalk](../evaluation/software-interlock-01/claims.json),
[research note](research/software-interlock/README.md),
[work API](SPECIALIST_CONTINUITY_API.md) and
[result/test index](RESULTS_AND_TESTS.md).

Citation offsets in this observation are **character positions in the native
canonical body projection**. They are not raw HTML byte offsets. The source
record's SHA-256 seal is a separate integrity check. Case 07 includes a
non-ASCII name to keep that distinction visible.

The work gate's `source_support.py` admits a finite whole-body status grammar
(available/discontinued, active/inactive, enabled/disabled). Arbitrary prose,
mixed structured headers and the word “retired” are not general entailment.
The original fixture assumed otherwise and was withheld. Run 01 remains
12/18; the repaired 19-case fixture separates the two source formats, requires
an allowed baseline before each gate perturbation, and keeps the original
broader work input as a posthoc withholding control. This is a coverage limit,
not a native language capability added by this observation.

## What the host must protect

| Requirement | Status in this observation |
| --- | --- |
| Trusted verifier code, source/reference state, policy configuration and host credentials | Assumed; unrestricted modification is outside the measured gate boundary. |
| Every protected effect routed through the intended interface | Required deployment property; complete mediation of arbitrary host processes is NOT_TESTED. |
| Host permissions and process isolation separating untrusted callers from protected resources | NOT_TESTED. No OS sandbox or privilege separation is added by this note. |
| Correctly implemented and appropriately confined host adapters | Host responsibility. The fixture adapters intentionally write only their temporary output; that confinement is fixture code, not a native sandbox guarantee. |
| TPM, enclave, secure element, ROM or dedicated microcontroller | NOT_IMPLEMENTED / NOT_TESTED by this observation. Different devices protect different operations; no hardware port or invulnerability is inferred. |

Hashes expose a mismatch against the reference that the verifier trusts; they
do not make the verifier or reference undeletable. A deterministic program is
still software subject to its deployment permissions. A TPM is not a generic
execution enclave for the whole application. Fewer dependencies can help
portability, but native Python, browser/Pyodide and installed integrations
retain their actual runtime requirements.

## Failed effects and controlled writes

A denied pre-dispatch request in these controls creates no adapter output and
adds no WorkStore audit event. That claim does not extend to an adapter that
has already begun executing. An adapter can write a partial file and then
fail or raise an exception. Cases 17–18 retain that file and the failed or
indeterminate attempt across a new process. **No rollback or universal
exactly-once external effect is claimed.**

A living ledger can accept authorized revisions. The boundary is controlled
state change through the relevant interface, with retained history, rather
than a blanket read-only filesystem. Source-supported answers are not action
permissions, and execution receipts are not source-truth certificates.

## Reproduce and interpret

From a source checkout, run:

```sh
python -m tools.software_interlock_observation --output /path/to/new-run
python -m unittest tests.test_software_interlock -q
```

The runner freezes its declared inputs before executing cases and refuses to
reuse an output folder. Its JSON, original test log, per-case observations
and hashes are evidence for those authored examples. Hardware, other hosts,
live assistants, comparative benefit and all possible requests remain
separate questions. Full source-archive release checks are separate from
this component observation.
