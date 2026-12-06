# Enki acceptance plan

Starting reporting commit: 54fe44d12f9badc3a394e0f539468c4609e2f2c7.
Shamash froze the preceding checkpoint, verified its ZIP and passed its exact
head. See the immutable clearance on #259 comment 7449770194.

Start from Experimental Lab → Intake and Research and identify the documented
preprocessing sorter guide. Use its commands with two newly written synthetic
text sources, input files and output kept in different disposable directories.
Generate a compare-mode graph, then call verify using unchanged source bytes
and peruse the verified result. Inspect the graph for exact source SHA-256,
original UTF-8 witness spans and candidate-only relationships. Expected: graph
creation and verification exit 0, graph retains both files and holds no
answer-support authority, and the independent opener matches literal bytes.

Copy the input files into a separate directory, change the report-room field in
one copy, and run the same official verify command against the unchanged graph.
Expected: exit 2 with a changed-source diagnostic and unchanged retained graph.
This is a benign integrity contrast for a new fixture, with no previously
frozen study input or stored result. Keep original and changed fixture bytes.
Test a fresh extracted candidate and selected sorter regressions; check
unchanged tracked source after each run. No system or test rules will change.
