# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `b6f10905911043e1582f4d06ef9a4d1472afe51a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `53e272a719800f50739dfa806e964050b039e89152cac93f5d7bcc232f170c14`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, Mitchell authorizes the next bounded lab run. Test native transfer after the importer repair. Compare old versus repaired mapper on identical #162 native bytes and exact matching inputs. Freeze both arm archives, source-selection rule, exact spans, stops and detached keys before execution. Include wrapped and compact positives, pointerless note, swapped receipt with identical text, and absent or duplicate target controls that reach target verification. Preserve compact and Document 21, prior #162 held material and first results. Score importer and native separately. Stop after the first comparison. Push a recoverable checkpoint and record the pins, seals, scores and exact resume command with production dispatch inactive.

### Implemented scope

- [Frozen comparison](evaluation/archival-inspection/editorial-footnote-transfer-01/PROTOCOL.md).
- [Runtime archives](evaluation/archival-inspection/editorial-footnote-transfer-01/ARCHIVES.json).
- [Packet seals](evaluation/archival-inspection/editorial-footnote-transfer-01/FREEZE.json).
- [Betty Note](evaluation/archival-inspection/editorial-footnote-transfer-01/BETTY_NOTE.md).
- [First comparison and held acceptance](evaluation/archival-inspection/editorial-footnote-transfer-01/RESULTS.md).
- [Detached readback and hashes](evaluation/archival-inspection/editorial-footnote-transfer-01/evidence/checkpoint.json).

### Validation recorded

- Selected seven new public-source cases and received a separate agent-sealed fresh packet of three. Verified both archive byte manifests and confirmed only the mapper differs.
- The old and repaired ZIPs each contained 147 files. Only the mapper differed. Ran the same primary, fresh and preservation inputs with exact archived #162 native bytes.
- Repaired produced seven public and three fresh verified receipts. Repaired passed one of two public positives, all five public control stages, both fresh positives and the fresh control. No incorrect binding, unsupported completion or execution failure.
- All 12 Document 21 mapper and 12 native preservation cases matched in both arms. The fresh wrapped positive had an actual old-arm whitespace divergence, an exact repaired trace and exact native citations.

### Limitations and blocked checks

- Overall acceptance held at the separate public compact case. Its proof stopped at the unchanged META prefix guard during pointer verification in both arms. #162 original held material remained sealed. No runtime editing or dispatch.

### Next steps

- Recover first responses and detached grades from the Betty Note. Stop at the first comparison; any native compact guard work requires a separate direction and freeze.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
