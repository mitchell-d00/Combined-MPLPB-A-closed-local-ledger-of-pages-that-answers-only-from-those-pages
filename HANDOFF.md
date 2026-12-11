# Repository handoff

Last reviewed: 2026-12-11.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `6446eb566782ed691a349c2def2d5b8fbd3861f8` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `dadc40df86f7baa77bcbbe04db6c179313a0027268cdf20b7839a1ce0224512a`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Can we do separating archive delivery would be the next size-reduction task. In same repo installation should already be small and fast

### Implemented scope

- Keep retained research evidence and old pins in the same repository; separate native application downloads from archive delivery.
- Publish the existing native ZIP, a direct wheel, application-only source ZIP and per-build size/hash/source-pin manifest.
- Reject stale wheels and unexpected archive contents; test isolated wheel installation and compact-source rebuild on supported Python versions.
- Keep full-source, desktop/MCP/browser and human research requirements separately scoped.

### Validation recorded

- Observed current public native ZIP: 452030 bytes; wheel expanded payload 1397782 bytes, only three runtime packages and metadata.
- Eight focused controls pass after preserving the first 6/7 test result; tampered wheel was refused with an earlier equivalent diagnostic. Exact committed-candidate qualification is next.
- Frozen candidate 8ebf2f27b107a693f18dab85ba790797cc6a72f6: native ZIP 452313 bytes, direct wheel 459939 bytes, source ZIP 458715 bytes / 111 source files.
- Python 3.8.20 and 3.12.14 both rebuild compact source, install both wheels offline in isolated environments and pass runtime/source-state/workspace controls.
- First map freshness check failed after the discovery update; preserve that pin/log, then separately refresh and recheck.
- Ten focused controls pass on Python 3.8 and 3.12, including oversized source/wheel and unsafe manifest paths; HTTP download replay also passed.
- Real-wheel qualification at 8449b6e4698ae1731c98309088758934d044f2ab rejected a valid nested dist-info/licenses/LICENSE layout. Retain this first failure; allow safe metadata nesting while keeping package modules flat, then separately requalify.
- Corrected helpers at 6446eb566782ed691a349c2def2d5b8fbd3861f8 pass real-wheel and compact-source rebuild/install qualification on Python 3.8 and 3.12; archive SHA-256 5f49774678fb0c2ff698333f52d4a6a99d38cb27674022280d168d86fc2927b9 passed CRC/inventory/all member hashes.
- First local full suite ran 2068 tests: 11 loopback PermissionErrors and 3 researcher-journey failures, 2 skips; retain failure. New final evidence ZIP SHA-256 f0628cadaafaea6bc6af8bfac5a0427af39e792e8fa73f9471fb668ef3da0489 includes the original artifact qualification packet unchanged.
- All 95 affected local server/journey checks passed with loopback access; final packet 988bb6f5354d7fa5dff452f3adc0536bf20d6d3ce65be0d923e485188188d67a retains prior packets and first full failure unchanged.

### Limitations and blocked checks

- Full clone size and historical archive storage remain unchanged.
- No PyPI publication, minimal desktop/MCP bundle or human study result is claimed.
- Timing observations describe one machine/network, not a performance guarantee.
- Pre-freeze diagnostic manifest is not pinned evidence; final qualification must use committed source.
- Restricted local regression failed; network-enabled contrasts, exact-head hosted CI and actual Pages publication are separate gates.

### Next steps

- Finish full regression and generated-map check, preserve original failures, publish evidence and exact-head CI.
- Ship compact downloads through the existing Pages pipeline only after required checks; verify actual published artifacts separately.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
