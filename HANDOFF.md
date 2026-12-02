# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `c94a7197a92dffe30a35a66976156cf6d6e7de6f` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `55bd5a9e6f757b6d66c98e3dba177c26530d975109a0c545e17749c0d40ee8c6`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Freeze one release control for #191. Start with one eligible exact witness, then add a second eligible document containing the same words outside the selected passage pack. Require an exact cited answer in the first case and a claim-free withhold in the second. Run it in CLI and Chromium, then run the full checks on the exact head targeting main.

### Implemented scope

- Run the frozen one-owner then two-owner release control against the unchanged Eshu-02 candidate. Send #191 through the full existing hosted suite targeting main.

### Validation recorded

- Eshu-02 release verification held. Both lanes passed the one-owner exact citation, then detected the second eligible owner outside the selected pack and withheld completion, but retained one claim and citation. The frozen claim-free control failed.
- Both corpus snapshots and exact ranked packs were reproduced from sealed pages. The duplicate had zero selected windows. See evaluation/archival-inspection/eshu-02/release-control/BETTY_NOTE.md.

### Limitations and blocked checks

- Release control failed after native ambiguity detection. The software checks are tracked on the exact #191 head. The same-operator held transfer and previous study grades remain separate.

### Next steps

- Hold #191 in draft and retain first results. Al can review the claim-retention gap in documentary composition after the exact-head check results.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
