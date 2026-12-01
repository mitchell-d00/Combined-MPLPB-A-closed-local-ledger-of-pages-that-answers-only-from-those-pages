# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `bc3f5437981a794e50f3d301de49fffb0864ba50` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `3b03eaa1cff82eb23b42c2b4ecde89be108d373aa85c43465df2ebf1616d0b02`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Also review past synonyms work. A eye could help. Betty is not spinning so give me full prompt when you finish

### Implemented scope

- [Al Note 0056](handoff/al-notes/0056-xaman-ek-prior-synonym-work.md) reviews the prior synonym work for Sweeps and scopes one Xaman Ek Eye comparison based on a pinned inline link.

### Validation recorded

- Replayed the persona synonym study with matching archived input digests and totals. All 41 focused synonym, graph, field alias, field form, and Dice Bag software checks passed.

### Limitations and blocked checks

- The full historical, stress and live-source studies retain their original score records. The new replay uses inspected fixtures. Sweeps implementation and independent transfer remain NOT_RUN here.

### Next steps

- Use the existing admission frame for Sweeps-01. Keep a separate pinned-link Eye comparison for reviewer navigation after first returns are stable. Preserve Billy’s 7/8 and all prior synonym results.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
