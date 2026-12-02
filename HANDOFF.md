# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `d5d528b951df0f4afc9647d4a103f630c492d9ef` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `dc4cc39aa5ad8da64d2a56b40cdc6f2890223e04140a9c7eb0e5a60688c1c6cf`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Tie it to Nabu and the paths too a turn tracker on Nabu would be cool

### Implemented scope

- Publish Imp — Incremental Mapping Process as a current turn card and retained handoff record in the Al Notes relay; connect players, collaborators and the built-in cast to exact evidence pins.
- Build the public Nabu turn tracker with a home card, four path links, path-filtered history, cast list and independently dated JSON snapshot. This repository retains the method/card; Nabu Sites retains website source. No live session monitor or automatic dispatch.
- Record Mitchell’s further direction: “And I’ll let you finish before we spin her again Al”. Check Betty’s returned #210; mark Mitchell as holding the decision turn and leave Betty stopped. No new Betty assignment.
- Document blind observer boundaries: Imp receives only approved neutral receipts; private content stays outside its inputs and the public site. Actual role isolation and blind enforcement remain unimplemented.

### Validation recorded

- Fetched #210 at de2aa7524a577db0c8da0791f54eed63729b8100; read protocol, oracle, runner, schedules and first returns. Verified all 28 new freeze/evidence entries plus 106 prior hash entries and replayed the new score byte for byte.
- Inspected all 12 primary read orders: ready cases close after one explicit verified audit; missing cases close at the first complete proof prefix. The new result is 12/12 primary and 3/3 controls. No model calls or experiment rerun.
- Read pinned Tartarus runbook at 8f70f5f2aa0e220d9829173b1f3b4a6aad6cd29e and notes 0044/0046; retained separate custody, judging, exposure, seal readback and reveal authorization.
- Nabu build passed with 70 project pages and 61 checkpoints. Five focused tests passed, including generated local-link resolution, public schema rejection contrasts, positive export and separate snapshot dates. JavaScript syntax passed.

### Limitations and blocked checks

- The public tracker is a manually reconciled snapshot, not session synchronization or identity authentication. No automatic cast invocation or blind observer access control is implemented.
- Managed browser preview relay timed out; browser QA is unverified. Nabu publication is tracked in the Sites source/deployment record, separate from MPLPB release verification.
- #209 remains 1/2 under its frozen scorer. #210 uses deterministic schedules and same-operator preparation/scoring; actor sequencing and independent semantic evaluation are not established.
- No MPLPB runtime change, merge, deployment or full runtime release test is part of this coordination update.

### Next steps

- Mitchell reviews #210 with Al and decides Betty’s next bounded assignment. Betty stays stopped until then.
- Refresh both Imp views after the next verified handoff or maintainer decision, preserving as-of dates, evidence basis and previous grades.
- Before any blindness claim, authorize and freeze a separate dummy observer study with allowed positives, forbidden-access controls and verified role/custody boundaries.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
