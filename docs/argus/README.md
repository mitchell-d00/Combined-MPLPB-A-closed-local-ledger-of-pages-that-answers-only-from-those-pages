# Argus PR relationship watch

Last reviewed: 2026-11-30.

Argus groups [Gremlin’s declared relationships](../gremlin/README.md) by
component. For a PR, it compares the merge base with the submitted head,
checks the relationship evidence against the exact head bytes, and reports
which relationships Al and Betty should review in their notes. A passing job
means the report was produced. Review findings have their own status.

```sh
python -m test_tools.argus --base BASE_SHA --head HEAD_SHA
python -m test_tools.argus --base BASE_SHA --head HEAD_SHA --component chronos --format markdown
```

The JSON includes exact revisions, proposed or documented relationship bases,
changed paths and observed evidence digests. The Markdown summary lists
findings that changed or require attention.

| Result | Meaning |
| --- | --- |
| Stale | Available head bytes differ from a Gremlin evidence digest |
| Unavailable | An evidence path cannot supply ordinary file bytes at the head |
| Review | Evidence digests match, and a relationship or an associated path changed |
| Removed | The base relationship is absent at the head |
| Unchanged | The inspected relationship and evidence match in the comparison |

The watcher reads committed Git objects and leaves the worktree and Gremlin
map untouched. It checks existing mapped relationships. A byte match leaves
the meaning of a relationship for Al or Betty to review. Scope and custody
remain those of the mapped records.

Al records the PR head, relationship IDs, evidence changes and the next
check in an Al Note. Betty records the disposition in her checkpoint and
links any repair or confirmed change at its tested revision. A new PR head
gets a new report. Keep the previous reading available if the evidence changes
again. The first review should include a real PR and a stale-witness fixture.

This PR watcher is a separate lab use of Argus. The original chunk-directory
experiment and its efficiency result remain recorded on [PR #147](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/147).
