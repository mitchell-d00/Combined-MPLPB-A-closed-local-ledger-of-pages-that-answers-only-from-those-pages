# Argus timing diagnosis on the original 1,000 pages

Last reviewed: 2026-11-29.

The released wheel and the archived Argus adapter were used byte for byte. The original single-worker timing method ran again with one warmup and twelve timed calls per route and arm. An additional interleaved run timed individual native phases. All observed resolved claims and exact witnesses matched within each route in the instrumented run.

| Route | Arm | Header lookup and coverage | Candidate projection and census check | Native parse, proof and output | Witness admission | Final source recheck | Whole warm call |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| DIRECT-01 | Flat cache | 0.001 | 2.046 | 247.724 | 0.035 | 946.541 | 1,195.324 |
| DIRECT-01 | Argus cache | 2.320 | 1.828 | 250.626 | 0.035 | 949.334 | 1,201.542 |
| DIRECT-02 | Flat cache | 0.001 | 2.013 | 254.169 | 0.033 | 953.447 | 1,206.955 |
| DIRECT-02 | Argus cache | 2.681 | 1.902 | 252.694 | 0.033 | 928.844 | 1,202.011 |

All times are milliseconds. Medians are taken independently. The native parse, proof and output field is the residual after subtracting timed candidate reread, admission and final recheck. It does not separate parser, verifier and contract construction inside that residual. The candidate projection and census check field excludes the cached lookup. No lookup timers change any proof work or its limits.

| Route | Initial passage index | Passage index after withdrawal | Cold flat / chunk build | Flat / chunk rebuild |
| --- | ---: | ---: | ---: | ---: |
| DIRECT-01 | 2,839.25 | 2,763.29 | 269.26 / 283.32 | 239.81 / 251.62 |
| DIRECT-02 | 2,840.65 | 2,683.25 | 248.73 / 271.54 | 237.27 / 241.64 |

Rebuild followed the same irrelevant record withdrawal in both arms. These are instrumented observations, with one build and rebuild per route. Argus checked 124 headers, reconstructed 990 members, and found one chunk containing four possible memoranda. Initial passage-index construction sits outside the warm call.

The final source recheck accounts for roughly four-fifths of the observed warm call. Header checking costs about 0.2% of that call. Even eliminating the measured header time would leave the frozen 15% warm threshold well out of reach here. The uninstrumented rerun produced flat/chunk median pairs of 1,143.21/1,122.41 ms and 1,173.34/1,144.01 ms. Those small differences do not establish a reliable optimization. The original Argus result and disposition remain pinned. [Raw timing reproduction](evidence/efficiency.json) · [Phase observations](evidence/phases.json)
