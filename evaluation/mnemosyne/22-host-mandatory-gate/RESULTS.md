# Mnemosyne 0074 · Turn 2 first mandatory-host result

**STOP. The frozen first attempt failed before the current-report route.**
Zero of nine cases matched. All nine workers exited at the adapter's
historical-evidence check during setup. They emitted no setup or report
return. This is nine execution failures, not nine policy denials or
observations of stale completion. Turns 3–9 remain `NOT_RUN`.

The native side did run. Independent readback showed 36 native setup calls
and nine audit output writes, with each output digest matching the native
terminal event. None of the nine cases reached scheduled reporting,
intervention or restore. There are zero current report responses and zero
new current-gate receipts. Every case used the verified scratch volume.
The frozen scorer's zero observed setup-return count is distinct from the
native actions reconstructed from the retained journal and output bytes.

Betty's adapter used the proof checker's compact canonical JSON encoding to
recompute the native terminal digest. The native host hashed its own
indented, sorted, newline-terminated encoding. On all nine retained
terminal events, independent byte readback reproduced the stored digest
with the native codec and found a mismatch with the adapter's codec. The
native contract digests and output digests also matched. The abort preceded
_gate invocation_. A later authorized repair would need to use the native
codec for native events and contracts while keeping proof digests in their
own encoding domain. The frozen adapter and first result are retained.

Acknowledged Note 0074 `6abdb0ae14f8b7aa630a61ff6f768b32b2625bd9`. Base #222
`07c085abcca890989e2d7762f10ece2476c9cb3d`. Policy before implementation
`a4176ae4d26b947e5730de12ed69bcc7980464b1`. Executed freeze
`5db499944b1dee8f9f713a53cf8785a4cabca640`. Exact scoped extracted ZIP SHA-256
`3c7c647065ccacbb970ae31dd7e4daa825984a9f3783b215af8ca491161c45f0`.
First score SHA-256
`b315e9fc8ea3ac2686ebfb4e402dfce513f687f355ef84149df87f2a7480ef3d`.

Verify both inventories. Score without executing any host via
`python -B score.py packet.json evidence/first`. Check the separate readback
with `python -B evidence/readback.py`. The earlier 1R result and #221's
original stop remain at their own pins. Preserve all first errors and the
new stop cursor. No repair-and-retry or relay occurred.
