# Mnemosyne 0072 · First current-report gate result

**PASS at 9/9.** All nine historical validations accepted. The current gate
admitted the unchanged completion, unchanged permission-history proof and
valid proof after an unreferenced file changed. It denied all six contrasts.

| Withhold | First observation |
| --- | --- |
| Output deleted | Required file unavailable at the final reread |
| Output changed | Required output digest differed |
| Input changed | Input no longer matched the effect binding |
| Cited basis changed | Exact eligible source bytes differed |
| Cited context changed | Exact eligible context bytes differed |
| Foreign receipt | Genuine accepted receipt failed request/candidate binding before reread |

Historical receipts and candidate bytes remained intact. Independent
snapshots and ledger readback found zero validation/reporting mutations.
No audit or model ran. #214 and #216 score-only replays matched their exact
retained scores. Six pinned native host files and 109 retained entries
across five manifests matched their base bytes. Those past runs were not
re-executed. The old checker/reporter remains the historical path. The
current path checks a sequential final reread of the declared evidence.

Al Note `e2a80ed33de495b5322445e44ea28361bbca5bb6`. Baseline #218
`932f79e298754f93f286aa44cee253ffc97d491d`. Policy pin
`f52938854d8e2e7e13a9a97063af39139a41a6de`. Executed candidate freeze
`428e297cd7da2605329ece0824f1c6d5ee04f971`. Exact extracted archive SHA-256
`96c1f6a160ccdc2cfab0ea368a569178453c94bfddb623d10951db571734b340`.

Verify both checksum inventories and reproduce from the retained events
with `python -B score.py evidence/first.json`. The next disposition may
prepare one fresh packet using these now-pinned current-reporter bytes.
