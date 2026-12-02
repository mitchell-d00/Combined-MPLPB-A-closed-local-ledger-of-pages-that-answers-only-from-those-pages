# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `4fff091216a0a3ce19ce516c2867ea1523290400` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `f57a634eec53850d01d73911ebe7045b3c6f96f90faec32e6a6a549fa869f666`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

It links to this check and make sure the repo is healthy

### Implemented scope

- Restore the README length budget by compacting its Method note, with the Nisaba, McPhetridge Method and B-Tests links and the exact quickstart block preserved.
- Use the existing release line limit in the PR infrastructure audit so the same violation is caught before merge.

### Validation recorded

- The pinned Al Note 0061 resolved through GitHub’s file API and raw endpoint. The rendered link first returned HTTP 503 and later returned the correct page.
- The main Pages run 46922564811 rejected the 185-line README. Its other twelve quickstart checks passed, and deployment was skipped.
- The corrected README has 179 lines. Its command block matches main byte for byte. All thirteen existing clean-install checks passed using a locally built native ZIP.
- The infrastructure audit passes on the candidate and rejects the earlier 185-line README when exercised against the preserved main text.

### Limitations and blocked checks

- GitHub reported a separate active Actions and Webhooks incident during diagnosis. The Pages quickstart failure was measured separately.
- Local quickstart and infrastructure checks certify the candidate inputs. Hosted exact-head checks and deployment readback remain separate.

### Next steps

- Verify this corrective PR under the exact-head archive and regression gates, then check the deployed URL and release report after merge.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
