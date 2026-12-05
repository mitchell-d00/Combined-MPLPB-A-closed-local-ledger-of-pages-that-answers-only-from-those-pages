# Packaging validation history

Last reviewed: 2026-12-05.

The first assembled file set passed the retained record checks but its pinned
sorter regression discovery failed: test fixtures and an import-time resource
were omitted from the scoped source archive. The full original failure stream
is retained here. The first correction added `resources` and `tests/fixtures/sorter`.
The second check exposed two header-scope fixture dependencies. The final archive
includes all `tests/fixtures` from the SAME PR189 commit. Both original failure
streams are retained. No upstream code, paper, grade or frozen result changed.
This was package preparation, not a new model or blind first attempt.
The final fresh-extraction result is published separately with the draft receipt.
