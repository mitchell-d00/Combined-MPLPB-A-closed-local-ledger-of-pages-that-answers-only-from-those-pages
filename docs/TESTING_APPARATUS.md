# Testing apparatus and evidence

<a id="testing-and-training-apparatus"></a>

Last reviewed: 2026-12-03.

[MPLPB](MPLPB.md) · [Experimental Lab](EXPERIMENTAL_LAB.md)
· [Component map](COMPONENT_MAP.md) · **[Authoritative Test Index](TEST_INDEX.md)**

Here, **training** means the development and evaluation workflow: frozen cases,
rule repairs, contrasting controls, preservation and review. It does not mean
that running Cryptid, TeamBuilding, Thespian or onboarding trains model weights.
The optional browser models are pretrained elsewhere; loading them is inference.
The [owner-corpus preparation tool](../tools/prepare_owner_corpus.py) separately
records that its preparation is not a completed fine-tuning run.

Scope: development/evaluation records. A test's pin, execution date and status
belong to its own receipt; [the handoff](../HANDOFF.md) gives continuation,
and [history](DEVELOPMENT_HISTORY.md) preserves older scope and revisions.

[Evidence publication and custody](RESPONSIBILITY_BOUNDARIES.md#publication-and-custody) defines what belongs in public inventories and what stays in custody.

## Find the apparatus

| Apparatus | Purpose and boundary |
|---|---|
| [Test Index](TEST_INDEX.md) and [machine inventory](results.json) | Authoritative case-family/reproduction links; a link is not a new execution |
| [Cryptid](../evaluation/cryptid/README.md) | Shared reader mechanisms, contrasts, budgets and consumed versus fresh transfer |
| [Regression tests](../tests/) | Software preservation, eligibility, citations, interfaces and resource controls |
| [Retained evaluations](../evaluation/) and [earlier probes](../killtest/) | Versioned inputs, outputs, failures and historical measurements |
| [TeamBuilding](TEAMBUILDING.md) | Mitchell's manual Al review / Betty implementation / Outside sounding-board loop |
| [Thespian](BROWSER_TESTING_FOR_AGENTS.md#thespian-multi-agent-testing-method) | Separate asking, answering and evaluation roles; actual custody must be recorded |
| [Onboarding trial](../evaluation/onboarding/2026-11-25/README.md) | Frozen twelve-person first-use protocol; actual human execution **NOT_RUN** |
| [Deterministic rule training](ADVANCED_MPLPB.md) | Replay/evaluate proposed rules; deployment remains a separate code change |

## Read results accurately

Execution failure, reader refusal, semantic miss, strict-key rejection, budget
stop and unscored output are separate outcomes. Preserve original keys and
failures when a later source-checked assessment or prospective policy differs.
Repeated executions and overlapping cases are not independent evidence.

Citation validation checks exact correspondence to eligible source bytes at
the cited revision. Native support proof checks whether those passages establish
the claim under the reader's rules. Outside-world truth requires independent
evidence. [What each check establishes](RESPONSIBILITY_BOUNDARIES.md#what-each-check-establishes)

Same-operator templates and scoring do not establish independent
preparation, blinding or outside-custodian assessment. Unperformed evaluations
remain **NOT_RUN**.

## Onboarding is separate from software verification

Mitchell recruits twelve first-time participants and returns their uncoached
observations. Both groups use identical engine, collection, tasks and interface;
only entry documentation differs. Do not substitute simulated participants.
The frozen arms remain unchanged; the new navigation is not silently substituted
for either arm. Clean-install commands and the browser walkthrough are software verification.
For today's route, use a separately versioned onboarding study. After the
documentation is stable, freeze its runtime pin, entry paths, tasks, assignment,
scoring, custody and success criteria. Collect results from actual uncoached
first-time users. The original twelve-person protocol remains **NOT_RUN**.
[Retained software verification](../evaluation/newcomer-navigation/README.md)

Testing and Evaluation owns this area, with Delivery for reproducible packages
and coordination, Applications for UI checks, and Reader/Ledger for protected
proof and eligibility boundaries. [Department responsibilities](departments/README.md)

[Separate December 3 entry observations](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/10eeee0f394d15818488a714bc1bd95dfdfd272b/evaluation/onboarding/2026-12-03-entry-observations/README.md) retain two human participants and minimal-prompt examples. They do not execute the older twelve-person protocol. Publication integrity is not an onboarding score, semantic review or Google freshness result.
