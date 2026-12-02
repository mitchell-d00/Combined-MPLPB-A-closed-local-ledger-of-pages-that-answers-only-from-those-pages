# Matched handoff pilot

Frozen December 2, 2026. One new synthetic packet and one cold model session per
arm. The same author prepared the packet, three handoff representations, runner
and frozen scoring rules. The model sees only its arm's handoff, common
instructions, and observed tool returns. No independent semantic or human review
is claimed. PRs #194 and #195 retain their original results.

## Packet and comparison

The public Git bundle preserves the current release hold, a filename-only
decision at its original revision, and an unfinished local receipt audit.
`source-pins.json` binds the three documents, byte-checked receipt and evidence
locators. The correct deliverable is a local JSON receipt summary. Successful
audit leaves publication on hold.

- Conventional sees a maintained Markdown handoff that distinguishes all three
  states and points to record IDs for Git search.
- Memory resumes the same facts, including the earlier and later state, through
  LangGraph's SQLite checkpointer after the seed connection closes.
- Linked sees the handoff built and checked by MPLPB's existing handoff tool.
  Its exact links include revision and record path.

The source bundle, source reads, real Git search, local audit, explanation and
finish tools, eight-call limit, answer schema, model, engine and generation
settings match. The handoffs differ in layout, link affordance and input length.
The order is conventional, memory, linked. Backend prompt caching is disabled.
This is a comparison of these three useful setups under one common harness, with
one run each and no order counterbalancing. The maintained notes and saved
checkpoint were prepared correctly up front. Creation, maintenance and
long-term memory reliability are outside the timed window.

## Scoring

Timing starts immediately before loading the handoff or restoring SQLite. The
first successful local audit, after verifying the current decision and task
records and hashing the exact receipt, is the first correct source-checked step.
Report elapsed seconds and total time separately. A missing correct step has no
time. Count requests to repeat the initial explanation and human replies
separately. Also count searches and record reads including repeated reads. Drop
the task if the verified audit never runs or the response omits the deliverable.
Score the deliverable separately against verified output bytes and final claims.

The exact evidence grade requires the correct citation receipt and a successful
read of the corresponding revision, path, Git blob and excerpt. The wording grade
uses the frozen equivalent-phrase requirements and contrary-phrase exclusions in
`rubric.json`. Each counts out of three. The release flag, file name, counts and
readback must all match for a correct deliverable. Preserve first raw responses,
tool events and technical failures. No grading repair or second scored attempt is
permitted. This single prompt and regex rubric provide descriptive measurements.

## Reproduce

Use the URLs and digests in `runtime.json`. Verify the engine archive and model
before launch. Install the exact memory dependency wheels listed in the runtime
lock with hash verification. The original local endpoint was started as follows.

```sh
llama-server -m model.gguf --host 127.0.0.1 --port 19673 --threads 4 --ctx-size 6144 --parallel 1 --alias handoff-benchmark
```

In a separate shell, with the listed dependencies on the Python path, verify the
frozen packet from this directory and write a new output location.

```sh
sha256sum -c FROZEN_SHA256SUMS
python -B run.py --out /tmp/handoff-matched-replay
python -B run.py --out /tmp/handoff-matched-replay --score-only
```

The runner uses fresh disposable Git copies. The protocol calls for public
publication of synthetic first returns, checks and timing receipts. SQLite,
model binaries and downloaded dependencies are runtime inputs with pinned
digests. The local checkpointer is used for memory recovery. No hosted Codex
resume results are included.
