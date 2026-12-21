# First citation-or-stop probe: retained result

21 December 2026. Protocol/runner freeze commit:
`9e9f470c220d2c6e397b4b70b12720a78214508f`. Native engine base:
`1a7effc505a84e7b718ba901194fdd2c87f4cadf`. No runtime rules were changed.

**Standard and Argus each matched 9/12 expected outcomes.** All nine synthetic
boundary checks passed in each setting. All three public-paper checks missed
supported answers. Those refusals are preserved as coverage failures.

| Measure | Strict / Standard | Strict / Argus |
| --- | ---: | ---: |
| All expected outcomes | 9/12 | 9/12 |
| Synthetic boundary cases | 9/9 | 9/9 |
| Supported answers returned | 3/6 | 3/6 |
| Missing/ineligible evidence correctly withheld | 5/5 | 5/5 |
| Conflicting owners stopped | 1/1 | 1/1 |
| Public metadata/prose answers | 0/3 | 0/3 |
| Unsupported positive returns | 0/12 | 0/12 |
| Read-only ledger preservation | 12/12 | 12/12 |
| Execution failures | 0/12 | 0/12 |

Standard and Argus agreed on all twelve normalized decisions, answer texts and
citations. The repeat control stayed unchanged in both settings. These are paired
deterministic development observations, not twenty-four independent samples.

## What actually changed under pressure

One eligible synthetic owner produced a cited answer. A conflicting second owner
produced a conflict stop. Withdrawing or tampering with the source removed support;
a declared successor changed the cited owner without reviving the predecessor.
Neither a misleading scope label nor an unrelated owner's record supplied an answer.
The relevant code paths were executed and their outputs retained; the experiment
did not add a new gate or give the probe permission to dispatch external actions.

The public checks exposed a different boundary. A labelled metadata transcription
(`Pings author: Mitchell D. McPhetridge.`) was not answered in the supplied question
form. Questions asking what pings instrument and what executable frames shape also
withheld, with `unsupported_question_grammar` diagnostics on the prose cases.
The public abstracts contain the requested support. They remain failed answer
coverage cases even though the native system did not guess. More investigation
effort did not resolve these misses.

## What this supports

The native implementation exhibited the declared citation-or-stop behavior on the
nine synthetic cases, and its current answer coverage missed the three public cases.
The same-input comparison gives no observed Argus advantage here. It does not prove
that the settings are equivalent in general, nor that prompt-level method use
requires native code.

The public-method transfer described in the supplied account and the executable
native probe are different observations. Prompt-level application is still
application. The exportable framed/task-only packets are prepared, but new chat
trials are **NOT_RUN**. No new Grok session, cold start, model comparison, independent
assessment, hidden-reasoning measurement or causal frame-induction result is claimed.

The accessed public author-page abstracts/excerpts supplied the primary wording.
Direct paper records/download links were blocked by HTTP 403. This is not a
full-text review of those papers. `sources.json` records the access scope and
quotation hashes. The original uploaded private notes/transcript are not reproduced.

## Inspect or repeat

`run-01/results.json` contains grades, exact revision, freeze hashes, source-file
pins and diagnostics. Each adjacent case directory retains the actual ledger,
record projection and full native output; repeated queries have a second raw output.
`PREPARATION.json` separates checkout/setup blockers from measured native results.
The [protocol](PROTOCOL.md) declares falsifiers and commands; the
[guide](README.md) explains the portable entry points. Keep this first run unchanged
when adding another run or investigating the three general coverage misses.

Portable packets expose final record states. They do not reproduce the native mutation operations or the repeated-query execution in a chat. The scorer uses declared exact values and quotations; a broad paraphrase-quality assessment would need a separately frozen rubric. These are visible authored cases, with no random sampling or independent judge.
