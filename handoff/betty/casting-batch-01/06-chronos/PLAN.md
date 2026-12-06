# Chronos acceptance plan

Starting head 26f5443ff0c56331c5534ef880803c31bbbe2cdc. Gremlin's verified
artifact, Imp turn and exact-head required conclusions predate this plan.

From the Chronos guide use the existing native event command to read
IR131-REPAIR on the project timeline. Confirm catalog byte freshness and
legitimate Git history. Expect event status ok, declared date
2026-11-28T15:44:54Z with role merge, and evidence repair at
cabcd140ee438b0a63784faa2c0fc4b2a8c54e66. Reopen that exact historical blob and
compare its SHA-256 to the returned evidence. Record Git author and committer
dates separately from the catalog's declared merge time and from this run.

Use a separate empty Git repository with copied catalog/index inputs as the
missing-history contrast. Expect unresolved, no event details and exit 1.
Run the existing C04, C06 and C07 fixture regressions for missing/stale pins,
uncertain dates and parent order with reversed timestamps. Neither case
reruns historical source cases. If baseline passes, retain a no-product-change
candidate and repeat from a verified scoped source archive with the original
public Git object database available independently of extracted files.
