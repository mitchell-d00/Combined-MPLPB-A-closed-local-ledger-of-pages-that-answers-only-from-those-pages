# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ebac16f5bd42e36f2ca3becaf6512b148bdbd765` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `fca11eeb25fd8013efe8cbfa81bcf9cdb7b9ceef378486e8fc7e83f0c3707178`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Horae-01B on draft #174. Freeze and verify the CLI explanations for unsupported wording, missing admission hours, and missing ticketless evidence. Replay all seven original cases and retain the draft for review.

### Implemented scope

- [Horae-01 frozen protocol](evaluation/horae/01-admission-hours/PROTOCOL.md)
- [Betty Note](evaluation/horae/01-admission-hours/BETTY_NOTE.md)
- [Horae-01B results](evaluation/horae/01-admission-hours/explain-withhold/RESULT.json)

### Validation recorded

- Verified and froze main 35ea840cb0a711f4316991b3bc948a333641043c.
- Baseline matched 3/7 conditions. Two opening answers preserved. Admission requests were unresolved or unsupported before the proposed rule.
- Archived candidate b38eca85858a5e4d516152008b7f21dff3baa463 matched 7/7 frozen checks with both opening claims and citations identical.
- All 19 ordinary-question tests and 83 related tests passed. Zero unsupported completions or execution failures.
- Archived CLI candidate ebac16f5bd42e36f2ca3becaf6512b148bdbd765 matches all 3 frozen CLI explanations in normal output and with --why.
- All 7 original native contracts replayed. Native and JSON comparisons preserve diagnostics and evidence after accounting for the CLI fingerprint and the temporary CLI ledger paths. 41 related tests passed.

### Limitations and blocked checks

- Fictional cases, finite admission wording and explicit proof.

### Next steps

- Review the current draft #174. The Betty Note links first outputs, tested revisions, and exact replay commands.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
