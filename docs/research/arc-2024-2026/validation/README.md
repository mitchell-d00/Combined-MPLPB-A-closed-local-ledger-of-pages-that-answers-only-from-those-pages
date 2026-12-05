# Retained package-preparation diagnostic

Last reviewed: 2026-12-05.

The first assembled arc ZIP, SHA-256
`e758f56d27d13d8b53f4dd37321fc8e02c20e3a9a2614683672ef1dc07b3a1c4`,
is retained as `first-package.zip`. The verifier stopped on a raw Git commit
object mismatch: two snapshots sharing source IDs S28/S33 used the same proof
filename, so the later commit object overwrote the earlier one. No research
experiment was executed or regraded. The captured streams here are a subsequent
replay of that same failed package state, not the original terminal stream.

The correction binds each proof filename to both source ID and full commit.
The native source archives and their research results remain unchanged. The
final verifier names source and commit on a mismatch. The failed package is
preserved as an invalid preparation artifact, not relabelled as a passing set.

An earlier wrong-path collection stop is preserved under
`acquisitions/package-preparation-first-error.txt`. It requested an unmerged
Argus result from main; the corrected collector follows its actual historical
commit instead. Both stops occurred before public delivery.
