# Tartarus local dummy gate plan

Starting revision 97a8b19afe862c516c9cc7e010eb24c7a5f13f3d. Outside’s
verified worksheet and both exact-head jobs precede this plan. Independent
Outside participation stays NOT_RUN.

Read the existing lab-only TurnGate from #169 exact pin and compare it to
the current source. Create a new SQLite store with fabricated public text
for packet, key and mapping, and explicit synthetic bindings for preparer,
runner, operator, judge and observer. Check one permitted prepare → run
transition through the actual dispatch interface. Reopen the independent
trusted audit and verify the receipt's action, actor, version, manifest,
artifact and previous seal. Rejected actor, wrong digest and duplicate
requests must leave gate state byte-identical at the logical snapshot.
No study, real key, reveal, or actor/model session. The role name would
be supplied by an already trusted transport caller; this is not identity
authentication. Repeat from a frozen extraction and selected handoff tests.
