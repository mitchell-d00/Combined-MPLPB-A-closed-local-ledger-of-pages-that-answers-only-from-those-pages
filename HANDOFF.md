# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `e2a80ed33de495b5322445e44ea28361bbca5bb6` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `cb53a9fce4953730bc741d07b87c0f8d6c19ca8c922f9a247bb198161eea717d`.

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

### Validation recorded

- Note 0072 published at e2a80ed33de495b5322445e44ea28361bbca5bb6. Its scoped coordination ZIP matched committed bytes and included the cast plan; the next-sprint relay was posted on PR #216 as comment 7378692783.
- Initialized the board with two Al-authored posts recording Mitchell’s direction and Al’s public review/next assignments. No blind-study content, key, assignment mapping, score or private reference is copied into the posts.
- Startup guidance checks visibility before board loading, preserves a neutral eyes-closed skip receipt, and explicitly labels this public file as coordination rather than implemented account isolation.

### Limitations and blocked checks

- Betty acknowledgment or new execution has not been observed. A published note/comment is not proof of an active session.
- Eyes-closed behavior is a pre-input operational rule; this Markdown file does not establish technical secrecy or role isolation. Blind roles require their protocol-approved view.
- The ongoing native Chronos/Pages infrastructure track remains separate from Betty’s experiment branches. Existing release requirements apply; no original grade or author PDF is changed.

### Next steps

- Publish the Hangout and its exact pin so reactivated open roles can recover the current plan, their dependencies and next owner.
- Betty acknowledges Note 0072 through the existing relay. Al continues the separate infrastructure track, posting only actual status/check evidence.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
