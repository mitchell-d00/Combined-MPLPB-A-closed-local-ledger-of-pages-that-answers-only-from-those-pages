# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `0829429856cb99fa8e423c188e14296208fde89d` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `ad0463c71ab99d164c79bc4718fcadda17c464104201696b521ec74688905690`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Give her a sprint

### Implemented scope

- Publish Al Note 0064 on the Al Notes relay branch, reviewing #204–#206 and assigning three sequential lab tests of request, contract and namespace binding.
- Betty probes the unchanged restore boundary, makes at most one prospectively frozen general binding repair if needed, and runs separately frozen two-request transfer. Each first result or blocker ends in a separate draft PR; no merge, deployment or production receipt-import interface.

### Validation recorded

- Read Betty’s #204–#206 reports, terminal host and scorers at #206 head 338a7653b8c25893897c824708706a301d71fd40. All 104 listed freeze/candidate/evidence hashes matched; all three archived scores reproduced byte for byte without inference or actions.
- Raw actions matched recorded dispatches for all four model sessions; both ready audit files matched their event digest and readback. #206’s hosted handoff check passed at the reviewed head.
- Documentation audit passed for 1,505 documents and 68 indexed evaluation families; historical metrics were not rerun.
- Gremlin refresh and freshness check passed on 77,635 tracked paths.

### Limitations and blocked checks

- Al changed coordination documents only. The three new binding tests are NOT_RUN. Host reports/stopping are distinct from actor-authored findings, which remain NOT_RUN.
- Namespace-local request identity is a prospective responsibility if not represented by the current host. The sprint tests a declared lab restore seam under trusted custody, not a public import API, hostile-host resistance or producer authentication.

### Next steps

- Betty acknowledges Al Note 0064 at its exact commit and executes its three bounded tests with separate freezes, first results, checks, draft PRs and remote readback. Preserve all earlier grades. Stop after three dispositions; no retry loop, merge, deployment or new model/memory comparison.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
