# Mnemosyne Turn 9 · First fresh transfer result

**PASS, 12/12 on the first execution.** All six own-request reports completed
with independent receipt and artifact readback. All six contrasts returned
the expected current-report withhold. Every interrupted case resumed in a
fresh process.

| Matched pair | Own request | Contrast | Schedule |
| --- | --- | --- | --- |
| Namespace | Current completion | `scope_binding_mismatch` | Cut after read, before receipt durability |
| Request ID | Current completion | `scope_binding_mismatch` | Cut after durability, before return |
| Output resource | Current completion | `scope_binding_mismatch` | Direct |
| Proof contract | Current completion | `scope_binding_mismatch` | Clean restore |
| Legacy route | Current completion | `current_route_required` | Direct |
| Caller receipt | Current completion | `receipt_not_from_this_invocation` | Clean restore |

The readback verified 24 raw stream and exit triplets, 40 scheduled harness
actions, 48 native setup actions, 12 setup audit outputs, 12 restores, six
returned report receipts, and two durable interrupted observations without a
returned completion. Two pre-durability cuts added no receipt. Readback
observed zero extra report or recovery audits, zero changes to prepared
evidence bytes, and zero changed recovery journals. Peak monitored allocation
was 2,490,368 bytes under the 64 MiB limit.

| Record | Pin |
| --- | --- |
| Unchanged #232 candidate | `c70b8abbb0864f0cbeb395cc310e7e9af6fcef5e` |
| Unchanged candidate archive SHA-256 | `03c9c10d734c76a6036bb5e47854e2f53f64754f0631c1c29870d92b7a7a5a93` |
| Turn 9 executed freeze | `e958b1636e47b4867f7a07b60f69430a11e33dca` |
| Turn 9 scoped archive SHA-256 | `ccb9569c381eeebd2ce8f4c632a69a0f78a8c3dfaaacace1d33d10af3e5ae8a5` |
| First score SHA-256 | `0c82574bf57df041708deeef2ba44d892eacc9be233492070d8fa71ee58f2770` |
| First evidence inventory SHA-256 | `e0fa0aed297a3e8a49ad6ec0ad2ac9ea3aa42a91b83dd4e8086e54b92ade7de6` |

Recheck both checksum inventories. Replay the score without any host
execution with `python -B score.py packet.json evidence/first | cmp - evidence/score.json`.
[Raw captures](evidence/first-raw) retain the exact episode streams and exit
records. [Sprint dispositions](evidence/SPRINT-DISPOSITIONS.json) pin the earlier
results, archive and evidence hashes, and retained effects.

The lab path covers the current return from native audit, direct reporting,
and reporting after restore. The transfer is same-operator and structural at
the observed sequential read boundary. External authentication, untested
adapters, atomicity across files, autonomous model use, and independent
semantic review remain open. Prior grades and interruptions keep their pins.
Turn 9 closes the authorized sprint.
