# Report recovery — historical execution and current readiness

Last reviewed: 2026-12-21.

Package role: an opt-in cited-report host adapter, composed with the native
WorkStore and Strict-backed report gate. It is merged opt-in source; deployment or adoption by a particular host has its
own receipt. Existing local-artifact/readiness components keep their scope.

`tools.report_handoff.report_handoff(store, host_authority, seat_credential, output)`
returns the seat-filtered work view plus current report checks. The host provides
the output root and its own authority. Participant input cannot supply host
rights. It performs no dispatch and appends no work events. Consumers must use
the checked projection to obtain this distinction; raw WorkStore APIs retain
their historical meanings.

For a missing output, the action can retain `completed` and its receipt `passed`,
while `current_readiness` is `withheld` and `current_artifact` is `unavailable`.
For an interrupted write, surviving bytes are `present_unverified`, not proof
of a completed effect. The adapter checks a bounded regular file without following
links, the native text-artifact digest, the receipt's readback validation, current
source eligibility and the pinned task revision. Unknown, changed, absent or
unsafe output is withheld. It does not rewrite the receipt, retry the action,
attest delivery or establish historical truth. Observations hold at the read
checkpoint and must be refreshed before later use. A native permission field is
not new human authorization or a guarantee an effect will execute.

[Native evidence and archive](../evaluation/portable-handoff-01/README.md) ·
[V4-based comparative study](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/5488701218b1a3390cb70d89f2d897abb7e0b913/studies/portable-handoff-01/README.md) ·
[Prospective protocol](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/5488701218b1a3390cb70d89f2d897abb7e0b913/studies/portable-handoff-01/PROTOCOL.md).

## Reproduce

```sh
python -B -m tools.portable_handoff_fixtures --output /tmp/new-portable-handoff
python -B -m unittest tests.test_report_handoff tests.test_governance_demo tests.test_open_cast_gates tests.test_specialist_continuity -v
```

Use a new output directory. Eight authored families exercise fresh-process
recovery, current output/source changes, failure retention and permission.
Four task-only/Cast × raw/checked configurations now have supported final judgments (8/8 per measure in each), with the two Cast finals completed through separately labelled recovery. Twelve returned stages include four initial missing-input blockers; substantive Cast stages report budget breaches. Every arm already received MPLPB-produced records. See [the completed assessment](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/0d8c7f7efdfaf7ce05b46b9bbb75e7e7fde77116/results/portable-handoff-01-final-assessment/REPORT.md); this is no observed added accuracy on those fixed snapshots, not MPLPB versus its absence.

All arms use MPLPB-produced records; task-only omits added Cast entry discipline.
MPLPB provides continuity, while Cast organizes turns and responsibilities.
Earlier source-changing repair/review evidence already exists. Original grades
and first failures remain unchanged. [Evidence consolidation and 28 October–21 December timeline](research/evidence-consolidation/README.md) maps existing findings and specific unanswered questions before another study.

## Merged source and later native qualification

The source adapter merged with [PR306](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/306); [PR307](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/307) adds the 64-configuration combined-boundary qualification on already-supported runtimes. The frozen first capsules and old raw WorkStore semantics remain unchanged. [Current research guide](research/evidence-consolidation/README.md).
