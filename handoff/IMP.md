# Imp — Incremental Mapping Process

Last reviewed: 2026-12-02.

Imp maps research turns among players, collaborators and the built-in cast.
Each acknowledged handoff and checked return adds a pinned connection while
earlier states stay recoverable.

**Mitchell holds the decision turn. Betty is stopped.** This is a manual
coordination snapshot, not live agent telemetry. Last reconciled:
2026-12-02 21:12 UTC. The public [Nabu turn tracker][tracker] connects this
record to Use/Shamash, Experiment/Enki, Look/Nabu and Method/Nisaba.

| Current state | Record |
| --- | --- |
| Al | Incoming Al, the current review session. Outgoing Al's switch is retained in [note 0061][switch]. |
| Completed Betty assignment | [Al Note 0065][active] at `d5d528b951df0f4afc9647d4a103f630c492d9ef`. |
| Last checked return | [#210 at de2aa752][latest]: 12/12 primary cases and 3/3 controls on unchanged host bytes. Eight verified audits, zero negative writes, all 15 post-closure probes denied. No model inference. |
| Review basis | Al read the protocol, runner, oracle, schedules and first returns. All 28 new freeze/evidence hashes and 106 prior hash entries matched; the new score replay matched byte for byte. The 12 primary orders were inspected. No model or experiment rerun. |
| Earlier grade | [#209 at 61ed4d5c][last] remains 1/2 under its frozen last-task-read criterion; 17/17 retained preservation was not re-executed. |
| Next decision for Mitchell | Review the return with Al, then choose Betty's next bounded test. No new experiment, merge or MPLPB deployment is assigned here. |

**Expected next handoff:** Al → Mitchell for judgment; Betty stays stopped
until Mitchell directs the next spin. The new prospective test supports closure
at the first complete evidence state, regardless of which role arrives last.
This deterministic, same-operator result does not establish autonomous model
sequencing or independent semantic review.

## Turn record

| From → to | Turn | State and basis |
| --- | --- | --- |
| Betty → Al | Binding sprint, [#207–#209][last] | Returned and reviewed; retained in [note 0065][active]. |
| Al → Mitchell → Betty | [Note 0065][active] | Authorized by Mitchell; exact pin acknowledged in #210. |
| Betty → Al | [#210 first result][latest] | Returned at `de2aa7524a577db0c8da0791f54eed63729b8100`; frozen execution pin `803b56bba605ae8b2ed9355aa5458f117f410489`. |
| Al → Mitchell | Checked #210 | Hashes, score-only replay and primary prefixes checked. Awaiting Mitchell's next direction; no new Betty assignment. |

## The players and the cast

Imp tracks research and coordination handoffs among people, AI sessions and
the built-in cast. Record which participant or component was requested, what
actually ran, what returned, and who checks or decides next. Charon can route
context, Gremlin can check relationships, Chronos can supply time, Janus can
hold a proposed path, Argus can check freshness, and Tartarus can govern a
blind turn. Shamash, Enki, Nabu and Nisaba provide the Use, Experiment, Look
and Method routes. A named route or proposal is not evidence of an active
agent or completed tool call. Follow the [cast guide][cast] and exact receipts.

## Eyes and freshness

**Current view: open public coordination only.** No blind material is included.
Imp's blind-observer mode is a design requirement, not implemented access
control. It must receive only protocol-approved neutral turn receipts and must
not ingest hidden packet contents, keys, judgments, assignments or revealing
metadata. See [note 0066](al-notes/0066-imp-turns-and-blind-observation.md).

Refresh after a role change, acknowledged assignment, returned result or
maintainer decision. Verify the referenced pins and distinguish a report from
readback. Git preserves earlier snapshots. A newer proposal does not change
the active assignment until Mitchell directs it. This card grants no authority
and does not automatically start work, monitor sessions, reveal a blind or send
messages. Unknown or stale state stays labelled rather than guessed.

[active]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/d5d528b951df0f4afc9647d4a103f630c492d9ef/handoff/al-notes/0065-mnemosyne-read-order.md
[last]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/61ed4d5ce359ded0c99f880b107647d50a7a13bd/evaluation/mnemosyne/10-binding-fresh/RESULTS.md
[switch]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/10f40db1835832df512a9984c2d85412063bacfd/handoff/al-notes/0061-al-to-outside-and-betty-preflight.md
[cast]: https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/meet-the-cast/

[tracker]: https://nabu-observation-index.games-inc-5395.chatgpt.site/turns/
[latest]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/de2aa7524a577db0c8da0791f54eed63729b8100/evaluation/mnemosyne/11-evidence-state/RESULTS.md
