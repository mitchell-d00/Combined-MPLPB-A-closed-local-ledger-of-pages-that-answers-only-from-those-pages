# Themis inventory coverage repair

Last reviewed: 2026-12-13.

Al found that equal incomplete PR maps could produce a current verdict. The
previous ceiling check established the highest retained PR number and could miss
interior omissions shared by the two observations. The saved public audit has
all 293 PRs and standalone issue #15 through #294. Its history, 33/33
qualification and original evidence remain at their original pins.

The [revised snapshot contract](PROTOCOL.md) binds a repository and inclusive
number interval to the first observation. Both observations must independently
account for each number as a PR or verified standalone issue. The collector
records the same-repository issue URL, number and provider identity after
checking the official response. Offline admission verifies the supplied
identity records, exclusive coverage and agreement. Authority for supplied
source claims remains an operator responsibility.

| Comparison | Prior result | Correction |
| --- | --- | --- |
| Both omit an interior PR | Stable, exit 0 | Unknown, exit 1 on both the exact legacy and coverage-bound inputs. |
| Both retain only the boundary PR | Stable, exit 0 | Unknown, exit 1 on both the exact legacy and coverage-bound inputs. |
| Only final map omits a PR | Drift, exit 1 | Unknown with missing final coverage, exit 1 once bound. |
| Complete recorded inventory | Stable, exit 0 | Stable, exit 0 with explicit coverage and issue proof. The exact legacy input yields unknown, exit 1. |
| Duplicate serialized PR identity | Duplicate key discarded | Exit 1 before a verdict. |

The original 33 cases reproduced byte-for-byte with the original runtime. Under
the new contract, 30/33 original expectation rows match. The three older
snapshot rows lack coverage declarations. They now produce explicit unknowns.
The earlier missing-final-snapshot case retains its unknown. Original inputs,
expectations and results are preserved.

The 13 frozen coverage cases passed, including independent omission controls,
valid issue gaps, stable coverage, main/head/issue drift and missing final
coverage. Seven extracted regressions passed on Python 3.8 and the development
interpreter. The broader focused group passed 34 tests. A fresh read-only
collection and exact replay verified a stable provider snapshot through #296
with one standalone issue. That smoke check is scoped to coverage.

[Source pins](SOURCE-PINS.json) identify the tested archive and runtime. The
package preserves Al’s verified review digest, exact first inputs and outcomes,
separate retests and fresh observations. Themis remains proposed pending Al
review and Mitchell’s shipping authorization. Nabu entries stay queued and
existing holds remain in force.
