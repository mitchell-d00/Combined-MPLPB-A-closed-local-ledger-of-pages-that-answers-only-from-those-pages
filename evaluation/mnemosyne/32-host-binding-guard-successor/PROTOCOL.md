# Mnemosyne Turn 8 · Evidence-runner successor

Mitchell authorized one bounded successor to the technical stop in draft #231
at `d43cf3f6c73f4b25770bdbc361f79188c0f96f4d`.
The original stopped cursor, eight retained returns, packet, and both
inventories remain on that pin. The #223 first grade remains 0/9.

The ten-case packet is byte-identical to #231. The prior runner stays at
its historical path. This successor changes only collection ordering and
receipt collection. It saves the exact child streams and exit or timeout
record to `evidence/first-raw/<case>/<episode>/` before decoding, inventorying
the fixture after execution, or looking up receipts. Collection failure leaves
those bytes available. The receipt from setup is checked against the bytes
and digest captured in the setup event. A receipt for a current report still
has to match its independent filesystem readback, and the unchanged scorer
independently checks the response, proof, bindings, and associated source bytes.

Use `/dev/shm/betty-0074-fixtures` as the explicit TMPDIR on the pinned tmpfs
device. Require at least 512 MiB and 4096 free inodes. Keep the original 64 MiB
fixture allocation budget and twenty-second per-episode process limit. Use a
fresh verified extraction with an unused evidence directory. The smoke
preflight exercises only storage and a harmless disposable Git repository.

Run once from the extracted study directory after `sha256sum -c
FREEZE-SHA256SUMS` and checking the copy of `packet.json` against the original.
Use an absolute destination outside the fixture scratch root.

```sh
TMPDIR=/dev/shm/betty-0074-fixtures python -B run.py packet.json /absolute/evidence/first
python -B ../23-native-codec-controls/host_score.py packet.json /absolute/evidence/first
```

Require 10/10 under the original scorer. Case 9 must emit an explicit
`withheld` response with `gate_record_unavailable`. A collector read failure
earns no host credit. Case 10 must still emit a current completion with an
independently verified receipt after the unrelated-file change. Preserve the
first disposition and stop even on a miss or technical blocker. Turn 9 remains
`NOT_RUN` pending Mitchell’s direction.
