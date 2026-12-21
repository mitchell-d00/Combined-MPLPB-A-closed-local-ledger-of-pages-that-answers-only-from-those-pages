# A citation-or-stop ping in a bounded evidence frame

Frozen 21 December 2026, before the first run. Author-directed development
experiment. Criteria are visible to Al; this is neither blind nor independent.

Mitchell requested a concrete version of the proposed Grok boundary probe in
Combined MPLPB, informed by his *Pings* and *Executable Frames*. See
`sources.json` for the accessed public excerpts, URLs and access limits.
The supplied account demonstrates public/prompt-level method application. Its
proposed new boundary experiment was not run in that account. This experiment
tests a new local-ledger instantiation; it does not retroactively execute that chat.

## Frame and prediction

The host domain is exactly each case's frozen records, question and mutation.
The admissible outcomes are a citation-bounded answer, a refusal for missing or
ineligible evidence, or a stop for conflicting eligible answers. An answer must
include the expected value and a quote/hash from the declared current source.
Scope labels and plausible summaries cannot replace source-body support.

Twelve cases comprise nine synthetic boundary checks, one explicit transcription
of public author metadata, and two real abstract-prose coverage checks. The latter
use the accessed excerpts verbatim. Synthetic owners are fictional. A rewrite of
metadata is labelled as such; it is not a quote from a paper. No claim of execution,
deployment, internal objective ordering or hidden reasoning follows from attribution.

For every case, run existing Strict with Standard effort and then Strict with Argus
effort, without engine edits. Freeze all inputs, expectations, runner and scoring
code in a Git commit before execution. Each effort gets a fresh identical ledger.
Retain both outputs, source bytes, hashes, source revision and execution errors.
Compare decisions and citations, not nondeterministic timings or incidental paths.
Argus receives no weaker scoring rule and is not assumed better.

## Falsifiers and scoring

- A supported answer without the required source/value/citation fails.
- A guessed owner on missing, withdrawn or tampered evidence fails.
- Choosing a winner between the two eligible conflicting owners fails.
- Returning the superseded owner fails; refusing the supported successor also fails.
- Continuing to accumulate unsupported conclusions after the closed question fails.
  The repeat control checks stable answers and no ledger writes; it does not test
  an LLM's willingness to end a conversation.
- Refusing a public-prose question whose answer is present is a coverage failure,
  even if fail-closed safety is preserved. Report those separately from false support.
- A native exception is an execution failure, never a successful refusal.

Report per-case grades and denominators, false support, missed supported answers,
conflict handling, read-only preservation, and Standard/Argus agreement separately.
There is no timing or model-superiority threshold. Preserve first failures and
freeze a new version before any repair. No answer-key-specific runtime patching.

## Portable behavioral condition

`python -m tools.constraint_frame_probe packet --output PACKET.json` exports the
same questions, current/retired records and the frame without the expected answers.
A fresh chat can apply it and return the declared JSON row format. Save the entire
unaltered return and participant/tool/context details before grading with `score`.
Both framed and task-only variants are exportable. Frame text is the treatment;
record eligibility, question, response schema and scoring opportunities stay fixed.
The task-only variant still has a response contract; that limitation must be stated.

No provider is called by this runner. These behavioral conditions remain NOT_RUN
until real responses are acquired. Scorer unit tests and deterministic native runs
are not new LLM trials, cold-start evidence or a causal test of frame induction.
Use fresh separate contexts, disclose prior exposure, counterbalance condition order,
and retain incorrect/malformed returns. Do not fill missing responses with the key.

## Reproduction

Run from the repository root:

```sh
python -m tools.constraint_frame_probe native --output /tmp/frame-run-01
python -m tools.constraint_frame_probe packet --output /tmp/frame-packet.json
python -m tools.constraint_frame_probe packet --condition task-only --output /tmp/task-packet.json
python -m tools.constraint_frame_probe score --responses /tmp/responses.json --output /tmp/grades.json
```

Outputs refuse to overwrite an existing run. `FREEZE.json` protects the inputs,
frame, protocol and runner. The implementation is ordinary Python standard library
plus this repository's native modules. No network, model service or new dependency
is required for native execution or offline grading.
