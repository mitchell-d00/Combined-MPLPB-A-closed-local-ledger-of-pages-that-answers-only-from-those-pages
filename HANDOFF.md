# Repository handoff

Last reviewed: 2026-12-09.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `d5d0b13475fc914d34a3bd0c814e39a9a0277ba1` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `0de6469ba3fed43cbcd6d8dfce386bfc63eedfc2920a8596e40fc45424d8c930`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

I approve; publish the prompt in the Nabu paper and, once the supplied public-recovery-report.zip is verified, rewrite the paper, provide a PDF and push the ZIP and papers under papers/ in both B-Tests and Combined MPLPB.

### Implemented scope

- Freeze the approved current-pin diagnostic proposal authorization before separate prospective verification.
- Append passing verification without changing original REVIEW/proposal/raw87/96 failure.
- Prepare the user-requested paper and first-run evidence as a separate publication after inspecting the supplied ZIP.

### Validation recorded

- PR280 frozen authorization comment7552843003 predates verification.
- Authorized96-case verification PASS:87 exact,9 pinned diagnostic-only,0 unexpected/failed,74 mutations rejected.
- Original operator report ZIP passed CRC with2 files; paper rewrite is pending its separate preparation.

### Limitations and blocked checks

- No new engine/blind trial, persistent comparator change, merge, deployment or other hold release.
- The model-navigation run is user-operated; results/trace remain separate from this diagnostic acceptance.

### Next steps

- Publish and read back the approved-verification packet.
- Complete the paper/PDF and matched paper/evidence publication in both repositories.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
