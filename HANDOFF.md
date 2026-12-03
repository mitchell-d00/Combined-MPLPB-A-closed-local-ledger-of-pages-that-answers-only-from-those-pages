# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a4c3716df01c79c63a3f9bb09d3019c6d6902f42` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c101db3737a5bd12d7e6e84c561ed2dadb0b2582d52ce59c38d8b06dccfe90bc`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Once you are done One remaining reconciliation: main’s Imp projection still stops at #231, while your directly authorized #232–#233 turns are documented separately in open #234. That’s the next status update to bring together.

The release backlog is smaller, publication works again, and the experimental work remains separate from shipped code. I checked public files and live workflow results; I didn’t rerun the experiments and merge

We need a ticker give imp a job to update it in real time as turns pass

Update Imp’s Nabu homepage frame. Replace “No live agent monitoring” with “Monitored by Imp.”

Connect the frame to the recorded turn-event ticker you’re implementing. Show the latest receipt timestamp and distinguish assignment, acknowledgment, start, return, review and stop. Explain briefly that Imp monitors published turn receipts; activity outside that route remains unobserved.

Preserve the current layout and evidence links. Keep blind material out. Publish the updated Nabu version, verify the deployed frame, and return its link and version.

### Implemented scope

- Reconcile #234 with actual main e5446c04f8fbf929aefa56d95d1e1531a785df59, retaining its M note and newer main TeamBuilding additions. Preserve #231’s original stop and Note 0075 cursor; record separately authorized #232 10/10 and #233 12/12 final closeout.
- Update Imp, Cast Plan, public API manifest and append ChatGitty entry 012 without promoting any lab implementation. Give Imp an explicit open turn-receipt job with a separately published feed, CLI publisher and Nabu refresh client.
- Keep role permissions and eyes-closed intake rules explicit. Read-only roles return neutral receipts for manual relay. A ticker event is not execution permission or process liveness.

### Validation recorded

- Public source readback at 2026-12-03T18:38:53Z verified main e5446c04 and unchanged #231–#234 heads, with #234 the latest PR. Reports were read; no new host/model execution or semantic adjudication.
- Six local receipt-boundary tests passed: first-record retention, duplicate idempotence, chain/order tamper detection, held/extra field rejection, immutable same-repo pins, invalid statuses/times and file roundtrip. Native bootstrap validates four imported public receipts.
- Repository infrastructure synchronization passed locally. Archive-first, hosted regression, current head remote byte readback and post-merge Pages checks remain pending at this source freeze.
- All 25 focused documentation, handoff, Gremlin and Imp tests passed. Gremlin/Chronos regenerated and documentation audit passed at the local candidate. Initial data-only public feed published at 7b4975d3188a4c65832baffa39d8a746ae45c40d; four exact open receipts were read back through the GitHub connector. Nabu UI verification remains a separate publication check.

### Limitations and blocked checks

- Near-real-time means refreshed published receipts; private or unreported chat activity is unknown. Polling, GitHub caching and networking can delay display. Blind semantic filtering is not implemented by the schema.
- This release’s bootstrap is dated; the separate public feed can advance without a main merge or site rebuild. Human authorization is not inferred from a phase label.
- The original #223 0/9, #231 retention stop and all frozen lab evidence remain untouched. Earlier score replays are not new experiments.

### Next steps

- Freeze/verify the combined source archive, publish the existing #234 branch, require all exact-head checks, and merge only when those gates pass.
- Verify main publication separately; publish Nabu ticker and verify its native deployment. Future authorized cast writers publish explicit open receipts at turn changes; read-only roles keep manual relay.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
