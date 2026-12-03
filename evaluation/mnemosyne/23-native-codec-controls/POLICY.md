# Mnemosyne 0075 · Declared codec domains

Acknowledge Note 0075 at `ad12821a36d15836501f4c016f98ab4282844c20`.
The stopped adapter and first run remain on #223 at
`199cfddfaa297830a17ba633efb0afcd1906ce51`.

| Field | Encoding and verification domain |
| --- | --- |
| Native terminal event seal and native host contract pin | SHA-256 of the pinned native issuer's sorted, indented, newline-terminated bytes. Outer envelope spacing has no bearing on the parsed event pin. |
| Native report/input/output file digests | SHA-256 of exact original raw bytes. |
| Proof contract, candidate and historical proof receipt | SHA-256 of the unchanged proof checker's compact canonical bytes. |
| Current observation envelope and inner record | The observation's declared proof-side compact codec. The exposed envelope digest checks its exact recorded bytes. |

Validate the historical envelope's native shape, seal, own request and bound
native contract at the actual adapter boundary. Foreign namespace rejection
follows the bound native contract pin. Each legitimate foreign object first
verifies on its own trusted contract. Unknown shapes or mismatches withhold
prior to current reporting. The verifier uses one codec per domain and
preserves the original artifacts. The new host-route scorer uses an
independently reproduced native encoding for its native contract assertion.
Other host-route assertions and expected outcomes retain their original scope.

C uses a fixed 20-second process deadline, the separately verified explicit
scratch root and 64 MiB fixture budget. Prepare only authorized local
synthetic foreign witnesses. The controls exercise verification, with no
audit or evidence write by the verification call.
