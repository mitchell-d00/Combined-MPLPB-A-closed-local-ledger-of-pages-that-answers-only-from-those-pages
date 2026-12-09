# Repository handoff

Last reviewed: 2026-12-09.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `1507be5a6d790425216eff124b77b6388c1f34f9` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `418a9d8b01b0b6bae0f72594706a587f66d8aaf8a004dd4cbd73ce385a06ac5c`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty — citation-budget-contract-01

Repository:
https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages

Fix the currently reproducible citation-budget crash identified in Al’s attached loose-ends report. This is ordinary development, separate from the held Wampus experiment.

Recover AGENTS.md, HANDOFF.md and the current working state first. Al reviewed main:
c1e54cbe2593a2bb5b3cb495379a5e7a26cd623c
Verify live main and record your actual starting commit.

Public historical diagnostic:
https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/141
Public fixture:
https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/efa4454d5618fb77ce2de156c39ad080bcfad445/evaluation/cryptid/wampus-generic-adjunct/development-operator.json

Al’s reproduction:
Source body:
<p>Name: Quartz Library</p>
<p>Opening time: 10:20</p>
<p>Location: east arcade</p>

Question:
At what time does Quartz Library open, and where is it located?

Profile: internal
max_chars: 8000
max_passages: 1

Observed: KeyError('verification'), reached through compound_fields.py’s temporary contract into passage_admission.output_budget.
At two slots: partial_answer / compound_field_budget.
At twelve slots: supported_answer with two claims.

Before implementation:
- Freeze and retain the current failure and comparison outputs.
- State the general contract/budget failure mechanism.
- Freeze contrasting tests using independently worded examples.

Repair the general failure path. Insufficient citation capacity must produce a bounded result or diagnostic, rather than an exception. Preserve atomic evidence requirements, fresh source verification and existing answer contracts. Do not increase budgets or silently discard required witnesses to obtain a pass.

Re-run identical failing inputs, contrasting budget cases, relevant source-state controls and the applicable regression/archive checks. Preserve first outcomes and separate retests.

Use a new scoped draft PR from verified main. Publish the report, exact tested source pins and an evidence ZIP containing HANDOFF-CONTRACT.md. Verify the published ZIP’s SHA-256, CRC, inventory and every member hash. Record exact-head CI separately.

Return to Al with literal PR/ZIP URLs, full commit, ZIP path, complete SHA-256, results and remaining limitations. Preserve any failure and report its exact blocker.

No merge, release, deployment, broader wording feature or held-study restart. Do not access held Wampus inputs. Keep #182, #241, Journey 10 and all other existing holds unchanged. Leave #160, #163 and #237 open. The remaining tidy-up items are a later task.

### Implemented scope

- Separate prospective citation admission from final answer contract updates while retaining atomic witnesses, deduplication and limits.
- Render the answer-level budget diagnostic for named field parts without a local diagnostic.

### Validation recorded

- Verified live base c1e54cbe2593a2bb5b3cb495379a5e7a26cd623c and preserved the first failure and comparison outputs. Froze independent contrasts at 0ed14462f11a70c91779bdd7877410f3e973cae9.
- Tested extracted commit 1507be5a6d790425216eff124b77b6388c1f34f9. Public one-slot replay withheld with zero sources and claims. Two and twelve slots preserved complete contracts apart from the verified code hashes.
- Passed 144 focused tests and nine CLI checks, with all source archive member hashes verified before and after execution. First admission, setup and CLI results retained separately.

### Limitations and blocked checks

- Scoped ordinary development using the public diagnostic only. All existing holds and open PRs remain. No merge, release, deployment, broader wording work or held study restart.

### Next steps

- Verify public evidence bytes and both required checks on the reporting head, then return to Al.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
