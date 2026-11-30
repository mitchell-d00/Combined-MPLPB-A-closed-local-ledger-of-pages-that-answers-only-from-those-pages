# Tartarus-01 — synthetic turn-gate results

Base `824d28ce71aafeb69abed1d615cb6081c7aaf365`. [Protocol and freeze](PROTOCOL.md) at `feb8fad90ffae270931c3b0dbc9e02e29493da8a`. [Draft PR #169](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/169).

| Archived candidate | Matched checks | Execution failures | Valid reveals |
| --- | ---: | ---: | ---: |
| First `4b2a7f358ea2864576335a8055688414511d5529` | 4/43 | 39 | 0/2 |
| Broker transport correction `be0d47e184b6574daf8ffb9353671bcdef7659f8` | 43/43 | 0 | 2/2 |

The first run’s broker hit EPERM on its socket reply. The [first attempt archive](first-attempt.zip) retains the checked candidate, execution log, observations and before/after state. A failed acknowledgment could follow a committed update. The retry changed the broker’s reply mechanism to descriptor I/O on the same private socket. The policy, fixture commitments and scorer held their original bytes. Both candidates were committed and archived before execution, and both were tested from extracted archives.

On the retry, the single-judge run and the two-judge, two-watcher run reached reveal. Twenty prohibited-operation controls left stored state byte-equivalent under the canonical state digest. The missing store failed closed separately. The runner, watcher and ordinary Mitchell operator could not read the key. A forged identity field was rejected. An ordinary operator process could not open the actual SQLite store. A second judge could not obtain the first judge’s score during the blind. Watchers saw progress and approved digests. The designated operator could request reveal only after the exact frozen judge set sealed, and each released artifact matched its committed bytes.

The caller received no acknowledgment at either injected interruption. A fresh audit process found the after-commit return receipt and exact sealed artifacts once and kept judging as the next legal phase. A duplicate return was refused. At the before-commit score interruption, the database still matched the previous checkpoint and the same uncommitted request was accepted once. Both scores remained intact at reveal.

The administrator controlled the launcher, fixture setup and the SQLite store. The ordinary Mitchell role could not override the tested gate, while someone with the administrator’s host account could. The two judges were separate synthetic role processes authored and evaluated by the same operator. Independent judges, recovery after host loss, third-party private custody and real footnote transfer remain `NOT_RUN`. This introduces no reader, production dispatch or deployment changes.

The [machine receipt](OUTCOME.json) pins the [passing archive](passing-evidence.zip), the [tested candidate archive](retry-candidate.zip), and their exact digests. The public evidence contains only the permitted synthetic fixtures released after legal reveal. See the [Betty Note](BETTY_NOTE.md) for restart and reproduction commands.
