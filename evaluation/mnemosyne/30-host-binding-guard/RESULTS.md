# Mnemosyne 0075 · Turn 8 first disposition

**STOP on evidence-runner failure.** The original ten-case packet has eight
retained first returns. All eight matched under a separate partial readback.
The first full-packet score does not exist. The missing-observation-record
control has no retained outcome. The irrelevant-file control did not start.
Turn 9 remains `NOT_RUN`. There was no retry and no change to the frozen host.

The first runner stopped with `NotADirectoryError` while processing the
missing-observation-record worker. This fixture had scheduled an observation
store obstruction. After the child process, the runner looked up the
setup receipt again using its old filesystem path. The path was now the
intentional blocking file. The exception occurred before the runner wrote
that case's first evidence file. The original traceback and eight earlier
first returns remain exact. The retained record does not establish the host
outcome for that ninth case. This is a retention failure in Betty's runner.
A separately authorized successor needs to save raw child output before
any optional filesystem lookup and verify the receipt from the observation
record relevant to the moment it was emitted.

The eight retained first returns account for 32 native setup actions, eight
setup audit writes, four restores, two current-report receipts and zero
byte-changing recovery journals. They show the covered own-request,
foreign-scope, substituted legacy-route and caller-receipt outcomes. No
setup or report effects are credited to the missing first return.

Al Note `ad12821a36d15836501f4c016f98ab4282844c20`. Base #230
`84001ec12a8d91d92d8ab256a6d071c7f4d42532`. Executed freeze `8829088526ddff1f1170d0f8293b078f02daaf22`.
Scoped extracted archive SHA-256 `061fd1ed06eb93cfd70659b5f296287353307ef17afc659defd10d5997222a85`. Verify both checksum
inventories. The additional, explicitly partial readback reproduces with
`python -B evidence/partial_readback.py` and does not invoke a host.
Earlier full grades and #223's original candidate, first outputs and 0/9
remain at their original pins. The successor cursor is stopped.
