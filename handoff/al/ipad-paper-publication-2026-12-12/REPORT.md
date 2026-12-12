# Paper publication metadata correction

Date: 2026-12-12.

The first publication head `0abccfcd93edc3e9f94b5e23c5f26acb13acfce0` failed infrastructure run 48972274595 / job 150625572778 with `Missing, duplicate or stale review marker: HANDOFF.md`. Regression run 48972274602 / job 150625572589 and archive-first run 48972274573 / job 150625572676 stopped at the same review-marker mismatch, before their remaining gates. Their raw first logs are retained separately. The generated handoff correctly used the explicit December 12 user-update date, while its documentation inventory retained December 11. The local documentation audit had run before that generated handoff changed.

Correct the handoff's current review-date inventory entry, preserve the raw first hosted log, and run the documentation audit after handoff generation. No checker is relaxed. Exact-head CI of the corrected reporting commit remains a separate retest.

The approved paper PDF, Markdown and paper/evidence/build ZIP are unchanged. The publication introduces no new runtime, evaluation, model or device study. All existing holds remain unchanged.
