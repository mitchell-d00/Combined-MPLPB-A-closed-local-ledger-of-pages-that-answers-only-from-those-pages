# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `25b9a759356de558f0638763623668f371292454` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `bb91d307caece8b05c39b690a00b2743b469b0bbb31010e6e6bb799246180d41`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, start Horae-01 — When can I enter?

Horae covers When, What, Where, and Who. This spin tests one distinction within When. Can the reader tell the difference between a museum’s opening time and the hours when visitors are admitted?

Pin current main and freeze the fixtures and expected results before editing. Preserve both working questions, “What time does Riverside Museum open?” and “At what time does Riverside Museum open?”

Run “When can I enter Riverside Museum?” against two synthetic records.

- Opening time only. The museum opens at 09:00. Recognize the admission-hours question and give a claim-free withhold because the source doesn’t establish visitor admission hours.
- Explicit admission hours. The museum opens at 09:00. Ticketed visitors are admitted from 10:00 to 16:00. Return the admission window with the ticket condition and cite the exact passage.

Check one independently worded admission question and one control asking whether someone can enter without a ticket. Verify that the diagnostic distinguishes unsupported wording from a recognized question with missing evidence.

Stop after this rule passes or you find the exact blocker. Preserve the first results, push a separate draft PR, and record the baseline, candidate, results, and resume command in your Betty Note.

### Implemented scope

- [Horae-01 frozen protocol](evaluation/horae/01-admission-hours/PROTOCOL.md)
- [Betty Note](evaluation/horae/01-admission-hours/BETTY_NOTE.md)

### Validation recorded

- Verified and froze main 35ea840cb0a711f4316991b3bc948a333641043c.
- Baseline matched 3/7 conditions. Two opening answers preserved. Admission requests were unresolved or unsupported before the proposed rule.

### Limitations and blocked checks

- Fictional cases, finite admission wording and explicit proof.

### Next steps

- Implement the bounded admission relation and run the frozen packet from an archived candidate.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
