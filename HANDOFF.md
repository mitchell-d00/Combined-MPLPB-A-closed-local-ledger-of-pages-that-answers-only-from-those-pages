# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `b4995910ef553a663123c5fe8e78411c4cf90e94` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `98cf3367c9950af82529092f693364c39616a3de5124e095560b6d1067aa7775`.

[Start with Charon](docs/CHARON.md) to recover your role and active track. [Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the relevant PR. Check whether the newest PR by creation time belongs to that track. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make notes etc let it a new al Betty or outside follow paths call it after the boat man on river Styx Charon I can’t spell it but let it guide new instances to grimline and Charon and the supporting tools so a new instance understands context like an active al or Betty just from read

Put it in the js API

### Implemented scope

- [Charon](docs/CHARON.md) gives Al, Betty, and Outside a path to the exact Al goals, current working state, Gremlin, Chronos, and the Janus proposal.
- The public manifest and JavaScript charon(role) surface the same navigation metadata through desktop and standalone browser transports.

### Validation recorded

- The first fresh chat reported broad goals and roles, cited main without an exact goals revision, and did not recover both newer Al goals subnotes.
- Passed the JavaScript API suite against the real Python browser bridge. Verified the Charon manifest payload, role selection, invalid roles and zero network calls.
- Passed seven desktop API and handoff tests, including the three Charon role paths and blank and unknown role rejection. The restricted run failed to initialize loopback sockets; the authorized retry passed.
- The documentation inventory audit passed.

### Limitations and blocked checks

- Fresh-session recovery through Charon remains NOT_RUN. The API supplies public links; callers verify current heads and Mitchell’s authority separately.

### Next steps

- Run a fresh repository-link comparison for each role. Preserve the first answers and separately score any direct-link retry.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
