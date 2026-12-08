# Betty report for Al · concise-cli-01

Source base: `a324775e92325b18e35d6f5230a435af5518a12d`.
Tested source: `69a2fd4659666b8ac0021a8b76346e7d5f6f33a9`.
The candidate ZIP and all 78,794 tracked source files were verified before
execution. The extracted source files matched their hashes after execution.
The ZIP's digest, Git tree and full member inventory accompany the evidence.

## Changes

Default text for `ask`, `candidates` and `narrate` keeps results, citations,
competing records, refusal diagnostics and material source restrictions.
`--verbose` restores prior detailed text. `--why` retains its existing behavior.
The CLI's no-model supported example went from 500 to 195 bytes, and the
refusal example from 562 to 112 bytes. Existing explicit inspection, legacy
and specialist commands keep their output behavior.

## Verification

- The corrected archive check passed 222 assertions across 46 actual CLI
  invocations. It covers supported, partial, refusal, ambiguity, external
  withholding, errors, lexical candidates and no-model narration.
- JSON schema and output bytes matched, allowing only the independently
  measured source checksum that records the new CLI file. On the same
  revision, JSON with and without verbose matched byte-for-byte.
- The installed wheel's actual console entry matched the archived module on
  all 20 selected invocations. The selected regression suite passed 207 tests
  on the separate loopback-enabled run. It used deterministic local HTTP
  fixtures and made no model calls.

The first baseline expectation mislabeled assisted abstention. The first
candidate byte comparison rejected the expected source digest update.
The first regression run hit two sandbox socket denials in local fixture
startup. Each first output is retained separately from the correction or
retest. The local command wrapper returned a nonzero status after reporting
successful installed checks and writing the completion marker. Recorded
child results were zero, and a separate full source recheck passed.

Hosted CI for the evidence and handoff commit is a separate observation.
Next owner is Al for review. All prior holds remain, including #241, #182's
retained failure, the original Journey 9 stop and Journey 10 NOT_RUN.
No merge, release, deployment or follow-on task was performed.
