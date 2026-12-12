# Repository handoff

Last reviewed: 2026-12-12.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ebd88e8bed164a46759154b608442e3a5b43af2b` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `42f4973df6525e50aeb22b90f1ad667a534ab07ad69e8556a4a993a683f8a995`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty — themis-acceptance-01

Repository:
https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages

Qualify Themis — Audit and Reconcile the Record — against its prospective acceptance requirements.

Core rule:
Every disposition needs a reason and a resolving pin.

Starting main:
7e3685765cc823512a35ec6795956b0a984166b8

Frozen proposed contract:
https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/7e3685765cc823512a35ec6795956b0a984166b8/docs/clio/audits/THEMIS_CONTRACT_DRAFT.md

Prior audit PR:
https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/294

Prior evidence ZIP:
https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/7e3685765cc823512a35ec6795956b0a984166b8/docs/clio/audits/2026-12-12/themis-01-evidence.zip

ZIP path:
docs/clio/audits/2026-12-12/themis-01-evidence.zip

SHA-256:
92f54649ca32b5c169810b9adad7281844757d9c2599d4d6e195b457a78fa080

Recover AGENTS.md, HANDOFF.md, handoff/update.json, applicable contracts and prior audit history. Verify live main and record the actual starting commit. Verify the prior evidence ZIP before relying on it.

Before implementing:
Freeze the acceptance protocol, fixture bytes, expected dispositions, complete inventory and grading rules. Preserve the proposed v0.1 contract and historical audit unchanged. Record which parts are manual, software-assisted or executable.

Implement a reusable, independently runnable acceptance runner and evidence outputs. Any new audit tooling must implement general contract rules, without branching on fixture names or expected answers.

Exercise every prospective contrast:
1. An open PR carrying a synthetic merge SHA: remain open/unmerged.
2. Clio draft and API-open labels: normalize equivalent states correctly.
3. A repaired historical failure: retain the failure and connect repair, retest, regression and actual integration pins.
4. A current unresolved regression: remain actionable with owner and bounded next check.
5. An intentional hold: remain held/NOT_RUN without execution.
6. Missing original custody: identify the missing original; give replacements separate identities.
7. An unavailable CI artifact with a retained Git fallback: distinguish availability from loss.
8. Three views derived from one source: retain their shared dependence; do not count independent confirmations.
9. A stale but valid receipt feed: report a coverage gap without inferring that later work did not happen.
10. Main or PR head changing during an audit: detect drift, preserve the original snapshot and explicitly reconcile or stop before issuing a current verdict.

Use synthetic fixtures or controlled local repositories for state-change contrasts. Do not modify public main, real holds or custody to create test conditions.

Add independently worded positive and negative contrasts. For every declared item require the correct disposition, scope and resolving evidence, or an explicit unknown identifying the missing observation. An expected unknown can pass its uncertainty-handling check; it cannot establish the missing fact.

Retain the first run before repairs. If anything fails, explain the general mechanism, make a separate correction and rerun identical frozen inputs plus relevant regressions. Keep original failures and later results side by side. Do not weaken acceptance criteria to obtain a pass.

Then run a fresh bounded audit using the qualified path:
- Freeze actual main, highest PR number, UTC observation time and visibility.
- Inventory every PR through that boundary, including closed and merged PRs; identify issue-number gaps.
- Continue prior audit history.
- Triangulate applicable cast outputs while recording shared sources.
- Produce dispositions, resolving pins, unchecked coverage, priorities, owners and bounded next checks.
- Check for main/head drift before publishing the current conclusion.

Publish a new scoped draft PR containing the runnable code, frozen fixtures, first outputs, repairs, retests, current audit and reproduction instructions. Update operational documentation and handoff with actual results and limitations. Keep historical records unchanged.

Publish an evidence ZIP containing HANDOFF-CONTRACT.md, inventory and member hashes. Verify its public SHA-256, CRC, exact inventory and every member hash. Record exact-head CI separately.

Return to Al with literal PR/ZIP URLs, full reporting commit, tested source/runtime pin, ZIP path, complete SHA-256, per-contrast results, coverage and remaining blockers. State precisely what qualified; passing this run does not establish independent certification or autonomous operation.

Themis remains proposed until Al reviews the prospective evidence and Mitchell authorizes shipping. Its Nabu card and clay tablet remain queued until that shipping record exists.

No merge, deployment, unrelated loose-end repair, bulk PR closure, history deletion or held-study restart. Preserve all existing holds and approved custody boundaries.

### Implemented scope

- Freeze and qualify reusable Themis disposition rules and read-only collection, retaining first outputs and repair.
- Continue prior Clio audit history with a fresh public inventory and targeted reconciliation.

### Validation recorded

- Verified the prior ZIP SHA-256, CRC and all 44 member hashes against live main.
- 33/33 frozen structural cases after the retained snapshot CLI exit correction. 12 cases exercised uncertainty only.
- Five extracted controls on Python 3.8 and the development interpreter, plus 32 focused local regressions.
- Live bounded inventory captured all 293 PRs through #294, and verified #15 as a standalone issue. Repeated main and per-PR fingerprints agree.
- Evidence ZIP SHA-256 8edbed071ad0f67962992825f852f06bc9ff9232f2a8a8a3b7a55fa0c0f11afa.

### Limitations and blocked checks

- Same-operator qualification and targeted public audit. Original studies, custody and independent assessment retain their existing scopes.
- Themis remains proposed. Nabu card and clay tablet await separate authorization and verified shipping.

### Next steps

- Read back the published evidence and record exact-head CI in the draft. Return to Al for independent review of the qualification evidence.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
