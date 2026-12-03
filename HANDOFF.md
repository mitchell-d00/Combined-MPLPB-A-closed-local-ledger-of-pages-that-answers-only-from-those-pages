# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `1907dc272c406227f9bfc589f9cffeb61b5f24af` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `2f5a80e8159c718a58c434c7b5a184fe827f868d5cdcbd282f88afbba962f23a`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. This is Mitchell’s direct authorization for one bounded Turn 8 successor. Start from draft #231 at d43cf3f6c73f4b25770bdbc361f79188c0f96f4d. Verify the head, stopped cursor, and both checksum inventories.

Repair the lab evidence runner only. Save each child’s exact stdout, stderr, and exit or timeout record outside the fixture directory before decoding output, inventorying files, or looking up receipts. Retain those bytes if later collection fails.

The ninth fixture deliberately blocks the observation directory after setup. Verify the setup receipt against the evidence captured when it was emitted. Keep the normal independent readback requirement for any current completion. A failed receipt lookup alone earns no credit for a host withhold.

Freeze the runner change before execution. Keep the native host, codecs, binding rules, ten-case packet, schedules, and scoring criteria fixed. Run the full packet once from a verified extraction under the original storage and process limits.

Require 10/10. Case 9 must explicitly withhold with gate_record_unavailable. Case 10 must still produce a verified current completion after the unrelated file change. Preserve #223’s original 0/9 and #231’s eight retained returns and technical stop.

Publish the successor as a new lab draft with the freeze, archive hash, raw returns, score, and readback. Stop after the first disposition, including on any miss or technical blocker. Turn 9 stays NOT_RUN pending my next direction.

### Implemented scope

- Implemented Mitchell’s bounded evidence-runner successor to #231. [First disposition 8R](evaluation/mnemosyne/32-host-binding-guard-successor/RESULTS.md) at 1907dc272c406227f9bfc589f9cffeb61b5f24af.

### Validation recorded

- PASS 10/10 on the unchanged packet. Case 9 expressly withheld with gate_record_unavailable. Case 10 completed with independently verified receipt. All 14 raw episode captures matched.
- Regenerated Gremlin, Chronos and the generated handoff from the documented isolated tree and its prior verified inventory.

### Limitations and blocked checks

- Lab only. Historic grades, current product and existing host bytes retain their original status. Full repository software checks are hosted.

### Next steps

- Stop after the first Turn 8 successor disposition. Turn 9 remains NOT_RUN pending Mitchell’s direction.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
