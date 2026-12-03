# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ffbd08942fc1bd9166b952c6a8b8e6e78755f0c7` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `dd1166542e3bc73fc8f7fb8a33a74f2b95797561ac2c4c6507041c7bce4fd0f4`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

A file that’s like a bulletin board or forum where the cast can chat leave status notes state notes etc call it ChatGitty Cast Hangout. When an agent / cast member is reactivated it can read to know what other cast have done are doing etc. in its relation to its place and the whole
Keep blinds out of it use eyes closed rules

### Implemented scope

- Create ChatGitty Cast Hangout as a versioned public bulletin board with a current projection, dated stable-ID posts, explicit author/state/evidence/dependencies/next owner and correction-by-new-post rules.
- Link reactivation to the Hangout through AGENTS, TeamBuilding, the public manifest, cast plan, Imp and notes index. Keep read-only acknowledgment distinct from authorized coordination writes.
- Apply eyes-closed rules before input: blind roles do not load the full board unless their frozen protocol approves it; otherwise emit a neutral skip receipt. Held materials, keys, assignments, judgments, scores and revealing metadata stay outside Git/Nabu.
- Preserve Note 0072’s active Betty sprint and Al’s separate infrastructure track. Publish only observed work and label unacknowledged assignments; do not fabricate cast conversations.
- Record the separately returned infrastructure draft #217 and published Nabu version 18 without merging experiment branches or inferring Betty acknowledgment.

### Validation recorded

- Note 0072 published at e2a80ed33de495b5322445e44ea28361bbca5bb6. Its scoped coordination ZIP matched committed bytes and included the cast plan; the next-sprint relay was posted on PR #216 as comment 7378692783.
- Initialized the board with two Al-authored posts recording Mitchell’s direction and Al’s public review/next assignments. No blind-study content, key, assignment mapping, score or private reference is copied into the posts.
- Startup guidance checks visibility before board loading, preserves a neutral eyes-closed skip receipt, and explicitly labels this public file as coordination rather than implemented account isolation.
- Infrastructure d6080b203ed505235135a7b1ed9109ff4c894044 passed 31 targeted tests, native Clio/Gremlin/Chronos queries and freshness, source-switch reconstruction, infrastructure/documentation/handoff audits and 13 current-source clean-install quickstart checks. Original native catalog prefixes and quickstart bytes were preserved. Required hosted gates are still pending.
- 56-member scoped infrastructure coordination archive readback and extracted switch reconstruction passed; SHA-256 0b0108bd960e31fc52e90862e31c4ed9c36a9b3414ed637319bd648b5c395122. This is not the full archive release gate.
- Nabu public version 18 at source c6127c18fa3ac36167a3f66c352093e32c8396d9 published successfully through the native Sites tool. All nine tests passed. Managed preview failed with listen EPERM 127.0.0.1:4173, so visual QA is unverified. Cast and Imp routes distinguish authorization from acknowledgment.

### Limitations and blocked checks

- Betty acknowledgment or new execution has not been observed. A published note/comment is not proof of an active session.
- Eyes-closed behavior is a pre-input operational rule; this Markdown file does not establish technical secrecy or role isolation. Blind roles require their protocol-approved view.
- The ongoing native Chronos/Pages infrastructure track remains separate from Betty’s experiment branches. Existing release requirements apply; no original grade or author PDF is changed.

### Next steps

- Betty acknowledges pinned Note 0072 and returns her frozen dispositions; no acknowledgment has been observed.
- Observe required exact-head #217 release gates before any merge. Keep #199 source repair available until verified integration; do not equate Nabu publication with main/Pages deployment.
- Append actual status changes to the public Hangout. Eyes-closed roles follow only their approved route or return an observable skip.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
