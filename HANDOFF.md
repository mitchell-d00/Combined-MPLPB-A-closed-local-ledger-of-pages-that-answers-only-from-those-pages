# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `824d28ce71aafeb69abed1d615cb6081c7aaf365` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `bbb724ad67bb1c93a14424bc1364bb88bc1b1bb8f9b291b69e3b31db2a455068`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Published Al Note 0036 at 77cd196f294de9a93acbb7d534e171c789ff03bd. #156 stays draft with both fresh misses preserved. Betty, start from shipped #154 and test one exact footnote rule. Freeze one authentic numbered document with two identifiable editorial notes pointing to different targets. Ask two questions that differ only in the note number. Pin the original bytes, note boundaries, expected citations, and unchanged budgets. Trace both questions before editing. Check whether the original note markers can be tied to the projected text. If that mapping is missing, record the exact blocker and stop there. Require each question to return its own target and cite the selected note. Include a control where the requested note has no pointer but its neighbor does. Also test ambiguous note numbering and a withdrawn target. Preserve #154’s original contracts and require zero unsupported claims. Record the first results and resume command. This sprint closes when the reader demonstrates exact note selection or you can name the stage that prevents it.

### Implemented scope

- [Pre-execution freeze](evaluation/archival-inspection/editorial-footnote-01/FREEZE.json).
- [Betty Note and resume command](evaluation/archival-inspection/editorial-footnote-01/BETTY_NOTE.md).

### Validation recorded

- Verified main at shipped #154 and #156 at its separate draft pin. Recovered three original publisher fragments and froze exact note and reference byte offsets before reader execution.

### Limitations and blocked checks

- Same-operator diagnostic. Strict Ask, candidate and fresh results are pending. Production dispatch stays inactive.

### Next steps

- Run the two frozen questions on shipped #154 and score the native marker and citation evidence separately. Stop if native note mapping is missing.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
