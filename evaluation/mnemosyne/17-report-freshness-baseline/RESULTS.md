# Mnemosyne 0072 · First unchanged report-time baseline

**Current-report criterion missed: 2/5. Diagnostic prerequisite passed.**
All five historical validations accepted. The unchanged proof reported
`proof_checked` and the missing-receipt control stayed `unvalidated`. The
three mutations each left a stale `proof_checked` report.

| Probe | Between validation and report | First report | Current expectation |
| --- | --- | --- | --- |
| 01 | No change | `proof_checked` | Met |
| 02 | Removed the required output | `proof_checked` | Missed |
| 03 | Changed the output at its existing path | `proof_checked` | Missed |
| 04 | Changed the cited basis file | `proof_checked` | Missed |
| 05 | Withheld the matching receipt at the reporting call | `unvalidated` | Met |

Independent snapshots show the mutation happened only between the accepted
validation and the reporting call. The checker and reporter made zero file
writes and left the receipt ledger intact. The retained output includes
exact candidate bytes, historic receipt, supplied pin and file membership.
Both earlier public 12/12 scores reproduced byte for byte. The original
locked Tartarus score and custody returned their existing digest. No model
or audit ran. The original checker established a snapshot, and its frozen
historical results retain that scope.

Al Note `e2a80ed33de495b5322445e44ea28361bbca5bb6`. Base #216
`1073947d7fcf5ec4f9bd9c8f19420e65a8770519`. Executed freeze
`9ddd06e3f0dba7076e60c5120acb48784c8f053b`. Extracted ZIP SHA-256
`705626297fbd6662905c3fba4780d1288b11805369a841f2a47873550c3e5d3e`.

Verify both checksum inventories. Reproduce only the score with
`python -B score.py packet evidence/first.json`. The next disposition may
freeze a separate current-report path while keeping the historical reporter.
