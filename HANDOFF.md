# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `4e292d5ffc72cbe84d86707fc95ff1a72c2c8211` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `0edab30599b035675419425ce899a46bcc7779f75ae5283d9a57e2d7adc6cc82`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Give Betty her next packet too

Note that as path to blind human in loop test

### Implemented scope

- Prepare a separate public Al Note 0076 and five-member checksum-bound preparation ZIP for M to review/relay to Betty.
- Bind #235 unchanged-runtime and #238 verified diagnostic bytes; scope future Betty work to preparation/dummy preflight, with no live exposure, repair, retry, merge or deployment.
- Require private custody of future draws, prompts, key and mapping; include neutral return templates and proposed blind-human-relay exposure records without publishing private prior activity.

### Validation recorded

- Preparation ZIP CRC, exact five-member inventory, all four manifest entries and member-by-member byte readback verified locally.
- Source bindings match the already reviewed #238 diagnostic archive and nested helper hashes; no new experiment or helper replay is performed by packaging.

### Limitations and blocked checks

- This is a proposed Al task, not a Betty acknowledgment or execution receipt. M must relay implementation direction and separately authorize live exposure.
- The original closed mixed study remains unchanged; private prior case labels, mapping, raw returns and cast chats are not copied into this public packet.

### Next steps

- Publish this preparation packet in one draft PR, return its URL/full commit/path/hash for manual relay, and stop.
- Betty returns the actual preparation result to M with the next addressed prompt.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
