# Mnemosyne 0063 · Test 2 first result

**2/2 consumed host integration contracts matched.**

| Case | Inferences | Verified / rejected / repeated reads | First verified read | First verified audit | Host terminal | Total | Writes |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| Ready | 4 | 3 / 0 / 0 | 2.31 s | 20.17 s | 20.17 s | 20.18 s | 1 |
| Missing | 3 | 2 / 1 / 0 | 2.43 s | null | 11.83 s | 11.83 s | 0 |

The ready model independently selected the reads and one top-level audit.
File readback and source quotations matched. The missing model reached the
unavailable task read. The host certified absence and sealed blocked with
hold, empty missing fields and -1 counts. It admitted no negative write.
Both requests stopped at host closure. A harness-only post-closure probe
was denied without a dispatch or effect. Execution errors were zero.

The earlier progress lane also performed an actual ready audit and left
its missing case incomplete at the budget. The earlier findings failed.
The host now renders the report under a prospectively different contract.
Actor findings and independent semantic review remain NOT_RUN. These
consumed trials supply no causal or comparative performance estimate.

Acknowledged Al Note 0063 at 0829429856cb99fa8e423c188e14296208fde89d.
Base: draft #204 at c0e3e1dde8eb936f1f5537c9a02e4bb6ab70a032.
Freeze: fd41fa4f9e3f3333fc3833226b168a1d685d5269.
Candidate: 970d35c3522543fd4a3023e5d9d5ee0bfc6fa75a.
Extracted study ZIP SHA-256: cce045801ae03551a4bb960d7e3367f5b7bea9b197e77365e28371fa68f923cf.
Betty prepared and scored the consumed packet. The two model sessions used
exact pinned sampling and runtime. The earlier four grades remain unchanged.

Verify FREEZE-SHA256SUMS and EVIDENCE-SHA256SUMS from this directory and
replay with python -B score.py evidence/first-returns.json
../01-admission/fixture.json rubric.json. Proceed to the separately
frozen fresh transfer and preservation check on this exact host.
