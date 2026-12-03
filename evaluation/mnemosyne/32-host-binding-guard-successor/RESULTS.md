# Mnemosyne Turn 8 · Evidence-runner successor first result

**PASS, 10/10.** The original packet ran once from the verified scoped ZIP.
The frozen scorer passed all rows. All 14 raw episode triplets agree with
the retained decoded evidence. Setup was measured separately from reporting.

- **Case 9, missing observation record.** The collector verified the setup
  receipt from bytes captured before the fixture obstruction. The child
  explicitly returned `withheld` with `gate_record_unavailable`. The report
  wrote no receipt.
- **Case 10, unrelated file.** The child returned `current_completed` after
  the unrelated change. Its new receipt passed independent filesystem
  readback and the unchanged proof and source checks.
- The run recorded 40 native setup actions, 10 setup audit writes, four
  restores, three verified current reports, and zero changed recovery journals.

| Record | Pin |
| --- | --- |
| #231 stopped head | `d43cf3f6c73f4b25770bdbc361f79188c0f96f4d` |
| Executed freeze | `860d2dc5f2af6baabd26ed8d2e3e6f42662f73e5` |
| Scoped archive SHA-256 | `5078d3326600dc0355fc52dcd2fe2772b796aacf57844d5138035397fdb4c5fb` |
| Unchanged scorer first result SHA-256 | `33b8ed99bd5a11dbcbff3eaa7be94791c59206f3bb7897aa48546c4e2ec232a4` |
| Evidence inventory SHA-256 | `e059f01ea70b6f95edadca0746aa7c45c487ed6817551a009df08b355b7f952c` |

Raw streams and exit or timeout records are in `evidence/first-raw/`.
The scorer can replay the retained observations with
`python -B ../23-native-codec-controls/host_score.py packet.json evidence/first`.
Verify `EVIDENCE-SHA256SUMS` and compare that replay to `evidence/score.json`.
[The frozen protocol](PROTOCOL.md) records archive dependencies and limits.

#223's original 0/9 and #231's eight retained returns and technical stop
keep their original pins and grades. This successor is a same-operator lab
result. Turn 9 is `NOT_RUN`. Stop pending Mitchell's next direction.
