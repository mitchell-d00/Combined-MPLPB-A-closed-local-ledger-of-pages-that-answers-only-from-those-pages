# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `874a4d523a6a5d464b000ec196e78d66a54cfd00` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `1a1f3cbd028b36f3dbe57a8f96739d88962fbd691a1252ffff9d2a58dd6ca25b`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Diagnose the three #155 misses with faithful wording pairs and fixed source state and budgets. Preserve every first grade. If justified, isolate one parser rule and compare a separate fresh packet.

### Implemented scope

- [Editorial wording protocol](evaluation/archival-inspection/editorial-memo-scope-01/PROTOCOL.md).
- [Consumed diagnostic receipt](evaluation/archival-inspection/editorial-memo-scope-01/evidence/diagnostic-receipt.json).
- [Candidate scope binding and resume commands](evaluation/archival-inspection/editorial-memo-scope-01/BETTY_NOTE.md).
- [First development and fresh results](evaluation/archival-inspection/editorial-memo-scope-01/RESULTS.md).

### Validation recorded

- Two faithful canonical rewrites proved their references on the released reader with exact three-span citations. A third request requires corroboration of a specific proposal and has no faithful pointer-only rewrite. The original #155 score is retained.
- Verified independent fresh seal for two authentic positives, withdrawal and author attribution. Kept the questions and key in private custody. Released baseline withheld on all 15 development cases.
- Implemented only the descriptive memorandum source binding. Existing verifier witnesses, ranking and budgets remain unchanged. Held questions and witness key were unopened at implementation.
- Development reached three exact positives and twelve frozen control stages, with preserved ranking. The original twelve #154 answers, three earlier memorandum contracts and four native link tests passed.
- On the independently sealed fresh packet, both positives stopped at recognition. A quoted subject failed the literal slot and a two-sentence antecedent remained unbound. Both controls withheld; the withdrawn target stage was unreached. Zero unsupported claims and failures.
- Retained the private raw returns and detached grades. No fresh-informed runtime change.

### Limitations and blocked checks

- The new scope is a printed dated memorandum selector for one outgoing editorial reference. No footnote-anchor or corroboration expansion. No production activation.

### Next steps

- Keep the candidate draft and retain the exact first results. Recover the raw archives under workspace custody using the pinned commands.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
