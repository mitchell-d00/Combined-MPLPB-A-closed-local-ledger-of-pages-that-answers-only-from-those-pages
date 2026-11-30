# Janus — Possible Paths Index

Last reviewed: 2026-11-30.

Janus preserves development paths suggested by experiments. A path can be useful
at a different scale, in a different workload, or in another project. The
[open-work register] tracks actual blockers and commitments. Janus records a
premise and a next experiment. Follow the linked reports for results and grades.

- **Gremlin** maps components, dependencies, and potential reuse. [Janus in Gremlin]
- **Chronos** records dated observations, decisions, and later experiments. [Janus in Chronos]
- **Al and Betty Notes** carry the design and implementation handoffs at exact revisions. [Al Notes]

## Maintain an entry

Assign a stable `JANUS-NNN` ID. Record the originating observation and pinned
evidence, proposed purpose, reusable components, prerequisites, unresolved
assumptions, owner, priority, and smallest next experiment. Record disposition
separately as `proposed`, `investigating`, `deferred`, `adopted`, or `declined`.
Append dated decisions with evidence pins. Link any approved work to its
authoritative open-work entry and any run to its own frozen report and Betty
Note. Keep potential reuse marked as a proposal until an implementation receipt
establishes what was used. A Janus entry grants no execution or release authority.

## JANUS-001 — Argus at a different scale

| Field | Record |
| --- | --- |
| Originating observation | Argus-01 preserved the tested native outcomes, including the late-duplicate controls, and missed its frozen efficiency gate. The flat reader remains deployed. |
| Pinned evidence | [Argus-01 results] and [original protocol] at `a4613fc445afd3e8cafc79445a6ff59efadb46eb`. Its [Betty Note] holds the original decision and resume instructions. [Open work and custody disposition] |
| Proposed purpose | Explore a separate, offline staged-review tool for a larger collection or another project. A smaller active working set or a traceable route across chunks could justify a slower review. |
| Potential reuse | Argus’s [chunk directory], the flat comparison and exact witnesses from [Pantheon-03], and the existing eligibility and snapshot checks. Find the related reader and archival inspection components through [Janus in Gremlin]. |
| Prerequisites | Mitchell selects the path. Use public inputs. Prospectively freeze a new workload, comparator, review task, scope, measurements, and acceptance limits. The original held packet stays sealed and `NOT_RUN` under its own protocol. |
| Unresolved assumptions | Can a reviewer keep fewer records active and still inspect every required witness? What do directory construction, membership checks, and resuming cost? Is the navigation trail sufficient to explain a withheld result? |
| Proposed owner and priority | Betty owns a separately authorized run. P2, scoped experiment. |
| Smallest next experiment | On one pinned public collection, compare flat and chunked review on the same cross-chunk task over two sessions. Pause before the final witness check, then resume from a recorded checkpoint. Require exact witness parity and no stale completion when a duplicate becomes eligible during the pause. Freeze a minimum reduction in peak active source bytes or records and a maximum elapsed-time cost; report initial build, resume, and source reads separately. Keep the final whole-collection membership check. |
| Handoff and timeline | [Al Note 0039], [original Betty Note][Betty Note], and [JANUS-001 in Chronos][Janus in Chronos]. A future run receives a new ID and Betty Note. |

**Disposition · proposed.** Recorded 30 November 2026 on Mitchell’s direction.
The original Argus decision and grade retain their own scope. A separate
objective requires a separate experiment and freeze.

[open-work register]: OPEN_WORK.md
[Open work and custody disposition]: OPEN_WORK.md#argus-01
[Janus in Gremlin]: gremlin/README.md#janus
[Janus in Chronos]: chronos/README.md#janus-project-history
[Al Notes]: ../handoff/al-notes/README.md
[Argus-01 results]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a4613fc445afd3e8cafc79445a6ff59efadb46eb/evaluation/archival-inspection/argus-01/RESULTS.md
[original protocol]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a4613fc445afd3e8cafc79445a6ff59efadb46eb/evaluation/archival-inspection/argus-01/PROTOCOL.md
[Betty Note]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a4613fc445afd3e8cafc79445a6ff59efadb46eb/evaluation/archival-inspection/argus-01/BETTY_NOTE.md
[chunk directory]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/0567ca52ab573a55286bddd2609e63b9eba0cf24/evaluation/archival-inspection/argus-01/chunk_directory.py
[Pantheon-03]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/024f22fb3a93c327628691ff82f956d0ee5eb029/evaluation/archival-inspection/pantheon-03/RESULTS.md
[Al Note 0039]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/494890e74afa02967f112bbb8a57b38022129d9a/handoff/al-notes/0039-janus-possible-paths.md
