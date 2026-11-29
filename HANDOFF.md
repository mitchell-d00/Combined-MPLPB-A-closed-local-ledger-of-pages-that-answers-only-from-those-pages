# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `60b4dcf5862d59f0dd4ba71ea41096e46e48d89a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `96db5e53c9f488a2fc86533a51593b407498a93ba2ff13b645a539e10e99baa8`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Published Al Note 0036 at 77cd196f294de9a93acbb7d534e171c789ff03bd. #156 stays draft with both fresh misses preserved. Betty, start from shipped #154 and test one exact footnote rule. Freeze one authentic numbered document with two identifiable editorial notes pointing to different targets. Ask two questions that differ only in the note number. Pin the original bytes, note boundaries, expected citations, and unchanged budgets. Trace both questions before editing. Check whether the original note markers can be tied to the projected text. If that mapping is missing, record the exact blocker and stop there. Require each question to return its own target and cite the selected note. Include a control where the requested note has no pointer but its neighbor does. Also test ambiguous note numbering and a withdrawn target. Preserve #154’s original contracts and require zero unsupported claims. Record the first results and resume command. This sprint closes when the reader demonstrates exact note selection or you can name the stage that prevents it.

### Implemented scope

- [Pre-execution freeze](evaluation/archival-inspection/editorial-footnote-01/FREEZE.json).
- [Betty Note and resume command](evaluation/archival-inspection/editorial-footnote-01/BETTY_NOTE.md).
- [First native footnote trace](evaluation/archival-inspection/editorial-footnote-01/RESULTS.md).
- [Preservation and first-return receipt](evaluation/archival-inspection/editorial-footnote-01/evidence/first-receipt.json).
- [Open mapping blocker](docs/OPEN_WORK.md).

### Validation recorded

- Verified main at shipped #154 and #156 at its separate draft pin. Recovered three original publisher fragments and froze exact note and reference byte offsets before reader execution.
- Both selected pointers and eligible target headings were in the index. Both requests abstained at interpretation with no rank calls, native proposals, claims or execution failures.
- Source-unit observation inspected all 1,658 canonical source characters in 17 units. Neither note number or original locator mapping reached native fields.
- Replayed all twelve #154 contracts and three earlier memorandum and absent-target contracts with exact parity. Four existing native documentary link tests passed.
- Rebuilt all three publisher fragments and the canonical and auditor spans byte-for-byte from the pinned volume. Extracted and compared first raw and score bytes from local private custody and reproduced the detached score.

### Limitations and blocked checks

- No native rule or release change. Numbered-annotation mapping blocked. The successor controls, fresh transfer and independent review are NOT_RUN. #156 retains its own draft and first results. Production dispatch stays inactive.

### Next steps

- Resume by rescoring the retained first returns using the frozen key and scorer. Revisit only after separately freezing a trusted projection or import receipt that binds an original note locator to exact annotation and pointer coordinates.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
