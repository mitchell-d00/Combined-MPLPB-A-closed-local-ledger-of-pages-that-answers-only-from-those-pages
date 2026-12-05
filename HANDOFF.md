# Repository handoff

Last reviewed: 2026-12-05.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `4483fbac91a28e4882484c9fece6f6e6a30a3041` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `fe3271c2b4fb77c24002250ff7f7cb027231bf9e5193d4b1e49ad75d975604f8`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Find all the evidence and put it with the papers in same file set so folks can run them from repo

When you find it and it’s paper make sure both are in b tests and mplpb it may be in b tests already

There was s no zip for the 8001 that’s just a code change

### Implemented scope

- Archive the four exact supplied paper editions plus the retained Testing OOCC and Comparative Experiments PDFs beside pinned public evidence in both repositories.
- Provide one standard-library offline verification, saved-output replay and pinned sorter software-check entry point.
- Preserve original RWE reproduction ZIP, old failures/results and precise source pins. Treat 8,001 as a code change; do not invent a historical companion ZIP.

### Validation recorded

- Fresh outer ZIP extraction passed full file/member hashes and CRC for 2,895 source archive members.
- All eleven subprocess checks passed: six saved B-Tests record replays, PPC scoring with byte-identical results, original 22-check RWE audit with byte-identical result, retained citation-proof scoring, pinned sorter regressions and a new explicitly labelled 8,001-byte code probe.
- Both initial packaging failures are retained; missing resources/fixtures were added from the same PR189 pin.

### Limitations and blocked checks

- No new model, blind, native OOCC, private corpus, judge or held study execution.
- The originally named MPLPB-OOCC-public-reproduction.zip and original 7,773-pair raw input were not recovered. Author clarified the 8,001 example had no separate ZIP.
- Private semantic inputs and scores remain excluded. Large retained paraphrase execution/delivery archives remain separately pinned with hashes; loose records and scores are included.
- Publication readback and exact-head hosted checks are recorded in each final PR receipt; no main merge or deployment is claimed for this archive update.

### Next steps

- Publish the identical file set and transport ZIP in draft PRs in B-Tests and Combined MPLPB.
- Verify remote outer/member hashes and paper edition bytes; give Mitchell the runnable paths and review handoff.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
