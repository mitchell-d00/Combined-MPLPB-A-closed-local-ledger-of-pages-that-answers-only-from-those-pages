# Calendar Calculator — source-bound date arithmetic

Last reviewed: 2026-12-10.

Calendar Calculator is the native D6 calendar component. It reads explicitly
selected Date fields through the strict verifier, then calculates an interval
or a date using a declared calendar and counting policy. It retains the source
citations. This component is separate from the Mitchell Tech scientific calculator.

Use complete eligible Date fields. Choose the date roles deliberately: a decision
date, effective date, request time and Git revision date mean different things.
A calendar result cannot grant permissions or retire an earlier source.

```python
from mplpb_answers.d6 import compile_plan
plan = {'schema':'mplpb-d6-v1','steps':[{
    'op':'day_difference',
    'left':{'record_id':'DECISION-1','field':'decision date'},
    'right':{'record_id':'REQUEST-1','field':'request date'},
    'calendar':'proleptic_gregorian','mode':'elapsed'}]}
report = compile_plan('PATH_TO_LEDGER', plan)
```

The native CLI is `python -m mplpb_answers.d6 LEDGER PLAN.json`; use `--json`
for the complete machine report. Operations include day differences, adding
months with an explicit overflow policy, and supported anchored relative dates.
Ambiguous/missing/qualified dates withhold. A single terminal sentence period
is accepted while the original citation keeps that punctuation.

The [calendar tests](../tests/test_d6_calendar.py) cover leap years, boundaries,
counting policy, incomplete dates and relative-date scope. Arachne can propose
a two-Date-field plan, but the caller confirms roles before native execution.
[Mapping guide](ARACHNE.md) · [qualification](../handoff/al/arachne-question-map-01/REPORT.md).
