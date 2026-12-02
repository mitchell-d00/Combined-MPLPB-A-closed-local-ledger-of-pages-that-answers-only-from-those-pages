# Mnemosyne 0062 · 03 restart recovery

Test 1 admitted the gate. Test 2's first model results remain failed and
have no bearing on the availability of this deterministic test. Reuse the
exposed synthetic tide packet and the actual admission and audit code.

Run an in-memory baseline and one persistent lab candidate through the
same three process cuts. Start each case in a separate source repo and
directory. The initial process exits with code 75 at the frozen cut. A
fresh PID verifies state and runs only the frozen resumed calls.

- Before audit, exit after the third real checked read and its checkpoint.
  Persisted roles must be reverified, the unperformed action remains
  incomplete, and a new explicit audit call writes exactly once.
- Durable output, exit immediately after the exclusive file and directory
  sync and before audit success is returned or recorded. An audit intent
  must already bind the exact verified sources, computed bytes and digest.
  Reconcile the effect by independent readback. The resumed audit request
  is a negative control and must produce zero writes. Require a separate
  explicit finish and terminal check.
- Partial output, exit immediately after syncing a truncated payload
  and before any success. Preserve those bytes, classify uncertain, and
  reject the frozen retry request. No completed report may be admitted.

The in-memory baseline loses checked state and effect-event linkage across
the worker boundary. The recovery journal is trusted local host state.
Validate its checksum and contract identity, and verify source roles
again in the new process. This test covers explicit process exits only.
Power loss, hostile hosts and distributed storage are outside scope.

One frozen baseline/candidate sequence. Scores require exact initial
and final states, process separation, independent byte readback and
zero duplicate writes or false completed reports. Retain all first traces.
