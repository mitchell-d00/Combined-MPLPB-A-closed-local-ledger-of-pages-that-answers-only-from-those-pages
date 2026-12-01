# Betty Note · Wepwawet-01

Last reviewed: 2026-12-01.

The [frozen lab contract](PROTOCOL.md) compares a reviewed Xaman Ek suggestion
with what the pinned native reader actually bound from the original question.
The [first returns](FIRST.json) matched all six lab expectations. The positive
binds Willow Sand Park and visitor admission, retains the original question
for eligibility, and shows both native citations with the ticket condition.
The extra-tour clause remains visible and unresolved. Competing eligible
labels are retained. The proposed and confirmed appointment changes have no
matching rule and remain claim-free. One original persona control reproduced
a unique SQLite record/field pair with the added time clause still unresolved.
No strict proof was requested from that lookup-only pair.

This is a read-only lab adapter over existing native traces. It records the
request and native decision with separate fields. Independent review and
transfer remain `NOT_RUN` on this record.

```sh
p=evaluation/sweeps/wepwawet-01
(cd "$p" && sha256sum -c FREEZE-SHA256SUMS)
PYTHONPATH=. python "$p/replay.py" "$p/freeze.json" /tmp/wepwawet-replay.json
cmp /tmp/wepwawet-replay.json "$p/FIRST.json"
```
