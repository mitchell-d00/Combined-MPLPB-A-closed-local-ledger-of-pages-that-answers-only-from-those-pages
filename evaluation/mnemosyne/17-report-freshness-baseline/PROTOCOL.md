# Mnemosyne 0072 · Frozen unchanged report-time baseline

Betty acknowledges Al Note 0072 at
`e2a80ed33de495b5322445e44ea28361bbca5bb6`, relayed on #216.
The source and first working base is #216 at
`1073947d7fcf5ec4f9bd9c8f19420e65a8770519`. The original snapshot checker
and reporter bytes are retained. Al's prior probes are consumed development
exposure. This public synthetic baseline tests a prospective current-report
expectation, separate from the original snapshot-validation grades.

All five candidates first receive their accepted validation at identical
basis, input, output and request pins. Case 01 remains untouched. Cases 02–04
respectively delete the output, change its bytes at the same path, and change
the cited basis bytes. The harness intervenes only after validation and
before calling the unchanged reporter. Case 05 omits the matching receipt.

The frozen current-report expectation admits 01 and holds 02–05. Continue
only if the untouched and missing-receipt controls hold, at least one stale
admission is independently observed, and preserved evidence checks hold.
Each exact report, historical receipt, and before/after membership is retained.
The runner allows eight references and five first probes. Preparation writes
only disposable fixture files. The checker and reporter are read-only. No
audit, model execution, private replay or human relay is assigned here.

Extract the pinned archive. Verify `FREEZE-SHA256SUMS`. Run once with
`python -B run.py NEW.json`. Score the archived first output with
`python -B score.py packet EVIDENCE.json` without executing the checker.
