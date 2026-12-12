# Themis — Audit and Reconcile the Record: proposed contract v0.1

Last reviewed: 2026-12-12.

**Every disposition needs a reason and a resolving pin.**

Status: proposed manual/software-assisted audit contract. Prepared after the
initial Themis-01 observations. No prospective contract pass, autonomous agent,
runtime enforcement, merge authority or independent certification is claimed.
M is the directing user; the user chooses the scope and any subsequent repairs.

## Inputs and coverage

1. Freeze the repository, current main commit, maximum PR number, observation
   time, visibility policy and audit tier. List non-PR issue-number gaps.
2. Recover the prior audits first. Retain their original sources, failures,
   grades, findings and holds. A new audit continues that history.
3. Capture every PR's GitHub state, draft flag, actual merged_at, head, base,
   merge metadata, report provenance and resolving URL. Keep body hashes and
   original public snapshots under their approved visibility.
4. Separate complete metadata coverage from targeted file comparison, actual
   execution, artifact readback and independent review. Identify unchecked work.

GitHub may supply a synthetic merge_commit_sha for an open PR. It does not
establish a merge. Normalize Clio's draft/open labels before comparing them
with API state. Older attribution/history rewrites can change ancestry while
preserving file bytes; a missing ancestor alone is not proof of lost work.

## Disposition requirements

| Disposition | Required evidence |
| --- | --- |
| Repaired / shipped | The earlier failure, separate repair, applicable retest/regression, tested source and actual integration/release receipt |
| Still actionable | A present discrepancy, source pin, affected obligation, current observation, owner and bounded next check |
| Superseded / content integrated | The successor record and a content or contract reconciliation; retain the original |
| Held / NOT_RUN | The applicable hold or unmet prerequisite; no execution or promotion inferred |
| Retired / unrecovered | The stopping decision and unavailable original material; replacements keep separate identities |
| Unverified | The missing observation or access limit. Do not replace it with a guessed outcome |

A record can be public on a branch and absent from main. A lab can pass its own
tests and remain unpromoted. A failed old result stays failed at its own pin;
current capability follows the later applicable evidence. Unavailable downloads
do not establish content clearance or prove that every copy was lost.

## Cast triangulation for diagnosis

| Component / literal function | Themis uses it for | Boundary |
| --- | --- | --- |
| Clio / historical navigation | Prior audits, PR reports, first failures and successor links | A dated snapshot is not today's live state |
| Chronos / typed timeline | Distinguish run, source, commit, publication, observation and merge dates | Date order alone does not establish authority, supersession or causation |
| Gremlin / dependency and revisit map | Affected components, declared relationships, owners and revisit triggers | Fresh bytes do not prove the prose describes the latest disposition |
| Argus / PR relationship watch | Compare exact base/head evidence and identify relationships requiring review | An advisory report is not a pass on relationship meaning or merge readiness |
| Imp / published turn receipts | Verify receipt integrity and compare recorded coverage with actual published work | A missing receipt is unreported state, not proof that no work occurred |
| Charon / recover working state | Bind the task and active report to the actual source revision | Role names and pointers grant no permissions |
| Shamash / inspect source support | Read exact eligible bytes and test a public current reproduction when authorized | A source claim or a proposed question is not independent truth |
| Enki / build and test route | Find applicable runners, package checks and relevant regressions | A test link does not establish execution or a passing result |
| Nisaba / method and scope | Preserve first outcomes, controls, custody and measurement limits | Method vocabulary does not replace evidence |
| Janus / possible paths | Record reuse candidates and the next proposed test | Proposal is not delivery or permission |
| Mnemosyne / current-output verification | Recheck a bound output's current evidence where the native route applies | A historical completion receipt cannot certify today's output |
| Calendar Calculator / source-bound date plans | Check a declared deadline interval with explicit date roles and counting policy | No omitted year/timezone or authority is inferred; native execution must have its own receipt |
| Nabu / catalog and guide | Discover selectable components and independent entry points | A catalog listing does not establish that a component was tested or shipped |

Keep each observation's source and dependence graph. Three summaries derived
from one report share one source. Different readback methods can expose a
disagreement without becoming independent reviewers or a vote. A contradiction
opens a diagnosis: identify which obligation differs and seek a resolving pin.

Worked example: the old open-work register lists the one-slot citation crash;
GitHub records #280 merged; a public current-source reproduction now returns
bounded abstention. Diagnose the register as outdated while the original Wampus
study's hold stays intact. Another example: Imp's valid chain ends before later
GitHub merges. Diagnose a coverage gap, not a failed merge.

## Output and stopping rules

- Produce an inventory, prior-to-current disposition table, prioritized actions,
  evidence pins, source overlaps, unresolved observations and next owners.
- Preserve the first analysis error and its correction separately from product
  failures. A comparison-label mistake is not a repository state change.
- Publish an evidence ZIP with inventory/member hashes and the shared handoff
  contract; verify the published bytes. Record audit, publication and merge dates
  separately. Add the audit to Clio's dated index.
- Repairs, merges, closure of old PRs, history edits, artifact deletion and held
  experiments require their own actual authorization and applicable checks.
  An audit finding does not grant those actions.

## Prospective acceptance contrasts — NOT_RUN

Freeze these before qualifying a later contract version: an open PR with a
synthetic merge SHA; Clio draft/API-open label equivalence; a repaired historical
failure; a current unresolved regression; an intentional hold; missing original
custody; an unavailable CI artifact with a retained Git fallback; three views of
one source; a stale but valid receipt feed; and a main/head change during audit.
Require complete declared inventory, correct scope/labels and resolving evidence
or an explicit unknown for every disposition. Preserve any missed contrast.
