# Themis prospective acceptance protocol

Last reviewed: 2026-12-12.

The proposed v0.1 contract, scoped to read-only audit reasoning, is the specification.
The starting source is main 7e3685765cc823512a35ec6795956b0a984166b8. Before
implementation, freeze this protocol, all 33 input and expected rows in order,
the proposal SHA-256, and the exact fixture inventory. Synthetic vocabulary,
evidence locators and timestamps are authored controls. No live PR, hold or
custody state is altered. The optional successor group exercises the proposal’s
content reconciliation rule.

The grader compares IDs, order, dispositions, scope, complete resolving pin
maps, missing observations, details, and ownership and next-check fields for
every row. Each verdict also supplies an explanatory reason from the rule in
use. Missing or extra items, altered pins, or incomplete records fail. Expected
unknowns require the named missing observation and receive uncertainty credit
only. They cannot establish the absent fact. For drift, stable scope and old
snapshot retention are graded together with denial of a current verdict.

Manual work selects scope, verifies evidence semantics and pin authority,
records dependencies, grades prose explanations, and prioritizes actions.
Software-assisted work captures provider metadata, checks retained bytes, and
compares specific records and dependencies. Executable work verifies the frozen
seal, grades structural verdicts, validates coverage and compares observed
snapshots. Synthetic fixture evidence URLs are identifiers and need no network.
The offline runner must use general typed rules and receive inputs separately
from expected answers. Retain the complete first run before any fix. Separate
any repair and replay by revision and output. Compare live PR state per
provider metadata and preserve missing observations; targeted dispositions
cannot stand for exhaustive historical re-execution. Operator-authored and
operator-graded, with Al review and Mitchell authorization still required for
shipping.
