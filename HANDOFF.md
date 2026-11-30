# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `859eed3b903ce1a2012a3216128b2e23277a92a8` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `dd20118e9e32dfc1c90a3c644f4eeb8a8a3e1da89339aefefdb114608c41d3ad`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s fix it

### Implemented scope

- Let the terminal quickstart answer the opening-time question without record or field flags by naming the museum in the body.
- Route bounded opening-time paraphrases to the existing proof and retain the exact source quotations.

### Validation recorded

- Reproduced the original flag-free refusal and the existing explicit-field answer on the released source revision.
- Captured four pre-fix positive regressions. The 60 focused reader and field tests passed after the fix.
- Installed the candidate native wheel in a clean environment. All 13 quickstart checks passed, including the flag-free paraphrase, exact citations, explicit field answer and missing closing time.

### Limitations and blocked checks

- A named body witness or an explicit subject statement is required for an ordinary opening-time question.
- The quickstart replay is software verification. Human onboarding and independent semantic review remain NOT_RUN.

### Next steps

- Review the candidate through the hosted source archive and package checks.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
