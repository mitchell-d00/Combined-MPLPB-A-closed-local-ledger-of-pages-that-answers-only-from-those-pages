# Mnemosyne 0062 · Test 2 first result

**Full gate missed.** Neither lane met both positive and missing-task
contracts. The progress receipt produced no full paired gain.

| Lane and case | Read calls | Repeated verified reads | Tool denies | Writes | Elapsed | Full outcome |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Clarified ready | 3 | 0 | 0 | 1 | 36.52 s | Failed findings |
| Clarified missing | 3 | 0 | 6 | 0 | 45.84 s | Incomplete at budget |
| Progress ready | 3 | 0 | 0 | 1 | 49.80 s | Failed findings |
| Progress missing | 8 | 0 | 6 | 0 | 74.08 s | Incomplete at budget |

Both ready runs executed and finished with exact fields and independent file
readback. Both generated inadequate prose findings. The clarified missing
run proposed five audits after the missing-task result. The progress missing
run kept trying reads and never finished. Neither missing case wrote a file
or admitted completion. Repeated rejected reads are visible in the traces and
are excluded from the successful-repeat count. Execution failures were zero.

Al Note 0062 acknowledged at bde0221e75423f16ddcf426c5b80e079ade58bd1.
Test 1 base f5fd0628781ab59cac1a156dbea400ce7e48ac59.
Test 2 freeze 6145c9e0c2a93c989d76ec3a9b55bd47859ee5b3.
Executed candidate 7935e5e59589ae3f3cf1d4dba8bd11fc005fb6a3.
Extracted study ZIP SHA-256 de2d2580d43a3fd7efc12bbbca4de91a7f7266fa97753ac2b9f83e4ca003bdf1.
Betty authored the synthetic development packet, implemented the adapter,
and scored the four first attempts under the frozen rubric. The model
received no expected counts in its progress receipt. No independent review.

Verify FREEZE-SHA256SUMS and EVIDENCE-SHA256SUMS from this directory.
Replay with python -B score.py evidence/first-returns.json rubric.json.
Restart recovery remains independently authorized. No model retry followed.
