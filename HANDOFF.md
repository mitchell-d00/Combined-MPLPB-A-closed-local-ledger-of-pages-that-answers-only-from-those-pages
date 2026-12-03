# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `6abdb0ae14f8b7aa630a61ff6f768b32b2625bd9` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `3d33215b3757a59335e122d43ae78ced5a0a1be5d24e9545e92994e99e2200e4`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

The unresolved step is verifying native events and contracts with their own encoder at the adapter boundary yes I see spin her Al

### Implemented scope

- Publish Al Note 0075 for the same Betty: ten-case codec matrix C, newly frozen nine-case host route 2R, then original turns 3–9 only if every prerequisite passes. Nine new dispositions maximum, separate drafts, no intermediate relay or model call.
- Retain #221/#222/#223 first results and old study cursors. Update current coordination and add a separate successor cursor; do not change Betty study source or old notes.

### Validation recorded

- Al checked 833 public Mnemosyne Git file identities, all four #222/#223 inventories (56 entries), exact 6/6 and 0/9 score-byte replays and byte-identical independent native readback: 36 setup calls, nine output writes, zero current reports or gate receipts. No experiment, audit or model rerun by Al.
- Read host.py historical/native contract verification, frozen protocols/scorers and independent readback. Adapter imported compact proof encoding for native event/contract hashes; the new scorer also expected a compact native-contract pin. Both native-domain uses need prospective correction; proof domains remain unchanged.
- The new contract requires ten valid/negative codec controls through the actual adapter boundary before 2R. Tampered/foreign/domain-substituted receipts remain rejected, and old failures remain at their pins.

### Limitations and blocked checks

- Assignment publication is not acknowledgment or dispatch. Current gate behavior remains unobserved in #223; native setup actions are distinct from missing emitted setup returns.
- Native Chronos remains on separate infrastructure track #217. No production change, merge/deployment, blind relay/reveal or extra new disposition. Same-operator structural scope and sequential-read limits stand.

### Next steps

- Verify and publish this coordination source; relay the exact Note 0075 pin on #223. Betty acknowledges once and freezes C before one scored run.
- Keep authorized/acknowledged/returned/checked states separate and advance only under named pass criteria and stops.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
