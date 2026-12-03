# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `34a78b7c8973a727b77b4a5f41d71a4cd77683eb` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `3fd536b8ffcc5a214552d1b5ca44522d9587942370bf3339be4f701d545ea2d7`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Ok give Betty her spin I give permission for w/e you spin what you can that’s not Betty space give cast the plan and let’s dance
A file that’s like a bulletin board or forum where the cast can chat leave status notes state notes etc call it ChatGitty Cast Hangout. When an agent / cast member is reactivated it can read to know what other cast have done are doing etc. in its relation to its place and the whole
Keep blinds out of it use eyes closed rules

### Implemented scope

- Al’s main-based infrastructure track, separate from Betty’s Note 0072 lab. Add six native Chronos continuation/milestone events with source pins/date roles and five links, retaining every pre-existing event/link.
- Integrate Clio map/overview, the verbatim M note and concrete Lab example, Gremlin dependencies/open work and ChatGitty Cast Hangout startup/discovery routes. Apply eyes-closed policy before input and keep held material out.
- Carry the exact #199 README line-limit repair into a main-based integration candidate. Keep its quickstart unchanged and the README below 180 lines; publish a fresh reviewable PR for required exact-head checks.

### Validation recorded

- Baseline is #199 at 34a78b7c8973a727b77b4a5f41d71a4cd77683eb on main 4fff091216a0a3ce19ce516c2867ea1523290400. #199 currently has only a successful handoff push check and pending combined status; full release success is not inferred.
- The old Clio source and untouched first return are imported from 636ea732e3e4f3e888473d838e476308deba4b7e. Original #196 raw-return checksum, all first grades and author paper copies are preserved.
- Note 0072 and the cast plan are published at e2a80ed33de495b5322445e44ea28361bbca5bb6 and relayed on PR #216. ChatGitty was published separately at ffbd08942fc1bd9166b952c6a8b8e6e78755f0c7 with visibility-before-input rules.
- Native Gremlin/Chronos refresh and freshness checks passed with 39 catalog events, 26 links, 37 project/2 source coverage and no unresolved pins. Query assertions checked all six Clio events, five linked switch observations and five Clio peer open-work entries; every original 33 event and 21 link entry is preserved.
- 31 targeted documentation, Gremlin, handoff and Chronos unit tests passed. Read-only CONT-196 reconstruction returned ON/OFF/ABSENT/RETAINED/AUTHORIZED_FOLLOWUP with zero model calls or audit executions. Infrastructure and documentation audits passed.
- All 13 clean-install README checks passed using a newly built current-source wheel (SHA-256 7af5d08b5145e669681af0a0cad34535b5c8cdab040fcdba8e2a3b2b9ba9eda0) in a fresh directory. README is 179 lines; quickstart command block matches the #199 candidate byte for byte. Human onboarding and deployed-site checks are NOT_RUN.

### Limitations and blocked checks

- Candidate integration is not main merge or deployed-site verification. Applicable required gates remain mandatory.
- No Betty branch/freeze/key or reader/work runtime change. Native project events describe historical observations and do not grant execution authority.
- A public Markdown board supplies operational eyes-closed rules, not account isolation. Blind roles need a protocol-approved neutral view or an observable skip.

### Next steps

- Archive and read back committed coordination files, publish the exact infrastructure candidate and link its public status from Nabu and the Hangout.
- Observe exact-head required checks. Merge/deploy only after applicable gates pass; otherwise retain the draft and identify the blocked gate.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
