# Mnemosyne 0062 · Test 3 first result

**3/3 frozen process-boundary matches.** The pre-audit restart
reverified all three saved roles, stayed incomplete before execution
and wrote one audit after a new admitted request. The complete-output
restart reconciled the exact file and refused a duplicate write. The
partial bytes survived unchanged and the resumed attempt withheld with
audit_uncertain. Successful resumed writes in the last two cases were
both zero. False completed reports were zero.

The baseline recovered no checked state and had no bound event for
either existing output. Every starting child exited with the declared
code 75. Every case recovered with a different PID. The partial case
has an actual truncated-file effect from the test cut, zero successful
audit writes and zero repeat writes. This verifies local process-exit
behavior on a cooperative host. Power-loss and hostile-host recovery
remain outside the measured scope.

Al Note 0062 acknowledged at bde0221e75423f16ddcf426c5b80e079ade58bd1.
Base 59aa82279c90a09419809fa357e8474cc3b8df01.
Freeze 605069a6e4decbb9e0c1173888a25de233ca8585.
Candidate a842c4cd0f228f9cf954ca039bb6aeaaee60cc84.
Extracted study ZIP SHA-256 f365ea14ba3932a984ce015a10f3c869455bd825d479236c7c6e0f878fed23d6.
Betty froze, authored and scored the deterministic process cases.
No model inference occurred. The Test 2 first grades remain failed.

Verify FREEZE-SHA256SUMS and EVIDENCE-SHA256SUMS from this directory.
Replay with python -B score.py evidence/first-returns.json. The next
authorized step is the separately frozen fresh transfer probe.
