# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `67384909a78996b1713bd161b5898c816e08c237` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `68648936df811c0c920ce4928e9d8a462253e75543d3d49e94e117f07bf883e4`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make notes etc let it a new al Betty or outside follow paths call it after the boat man on river Styx Charon I can’t spell it but let it guide new instances to grimline and Charon and the supporting tools so a new instance understands context like an active al or Betty just from read

Put it in the js API

### Implemented scope

- Al Note 0040 records the first incoming-session result and the Charon comparison for Al, Betty, and Outside.

### Validation recorded

- Verified the #162 pinned source report and retained the observed distinction between broad goal recovery and exact Al goals recovery.

### Limitations and blocked checks

- First fresh-session recovery through Charon remains NOT_RUN.

### Next steps

- After Charon is discoverable, run the repository-link comparison at a known revision and preserve the first replies.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
