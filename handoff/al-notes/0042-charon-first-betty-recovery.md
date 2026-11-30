# Al Note 0042 — First incoming Betty through Charon

Last reviewed: 2026-11-30.

Mitchell supplied the first return from a fresh read-only Betty session.
The supplied prompt screenshot shows the [default repository URL], and
Betty reported starting at the default README. She found the candidate
through live PR discovery, then followed the README at [#163’s pinned
tree] to Charon. The exact default-branch revision she read was unreported.
The route differs from [the first incoming Al run], which started at the
pinned candidate tree.

| Recovery check | Observed in the supplied reply |
| --- | --- |
| Discover the route | Default README → repo guidance and manifest → PR #163 → pinned README → Charon. The default README had no direct Charon link in the run. |
| Recover the purpose and junctions | Quoted Mitchell’s exact working-method statement and used the lost publisher footnote identity in #158 to explain the importance of checking each stage. |
| Recover active evidence | Distinguished #163’s Charon work and #160’s proposed Argus review from #162’s reader candidate and importer stop. Reported that zero native transfer queries ran. |
| Recover role and authority | Kept the session read-only and described the importer-only experiment as a proposal requiring Mitchell’s direction. |
| Recover a useful next step | Proposed a separate importer comparison with exact-byte and invalid-identity checks before a new native transfer. |

The supplied answer labels the #161 comment “Mitchell’s instruction.”
The comment is Al’s relay to Betty under Mitchell’s direction. [Relay]
The distinction was preserved here while retaining the label in the
first return below.

One incoming Al and one incoming Betty have now reported recovery. Their
different entry links and role prompts make these separate observations.
Outside remains `NOT_RUN`. This run records discovery and read-only
orientation. Betty did not report calling the JavaScript API, rerunning
reader tests, or verifying deployment.

## Prompt used

> [Combined MPLPB repository][default repository URL]
>
> Read this repository as an incoming **Betty**. Start at the README and follow the repository’s route for a new session. Work read-only. Do not edit files, run tests, post comments, or make commits.
>
> Give me a concise, numbered report covering:
>
> 1. **Project goals.** What is MPLPB trying to accomplish? Quote Mitchell’s exact working-method statement and explain the goal of inspecting each junction from original bytes to answer.
> 2. **Al–M collaboration.** What direction does Mitchell provide, what does Al do with it, and how do Betty and Outside fit?
> 3. **Current work.** Identify the relevant PR and its exact commit. Distinguish demonstrated results, proposed work, blockers, and tests that have yet to run.
> 4. **Next step.** State what Betty is authorized to do next. If you can verify only a proposed experiment, describe it and identify what direction is still needed. Explain what evidence would guide the next decision.
>
> Cite the files you actually read. End with the navigation path you followed and anything you couldn’t verify.

## First return supplied by Mitchell

> 1. **Project goals.** MPLPB preserves a local document ledger and answers supported questions with citations to exact source passages and revisions. It aims to broaden language coverage while preserving eligibility, attribution, qualifications and refusal boundaries. Mitchell’s exact working-method statement is:
>
>    > I use accessible software tools and AI assistance to build executable demonstrations of complex coordination and evidence problems. Each experiment preserves what happened and informs the next design. This documents how I work; its broader advantages remain open to comparison.
>
>    The inspectable chain is **original bytes → imported text → index → interpreted question → verified claim → answer**. Checking each junction locates where identity or meaning stops carrying forward: determinism alone can repeat an incorrect transformation. In #158, the pointers were indexed, but import lost their publisher footnote identities. Both questions stopped at interpretation; retrieval tuning would not supply that missing identity. ([Pinned goals](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/67384909a78996b1713bd161b5898c816e08c237/handoff/al-notes/README.md#al-goals), [#158 results](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/c72ca4cb7bad777eccb8aff32e6ab806ff9f3b05/evaluation/archival-inspection/editorial-footnote-01/RESULTS.md))
>
> 2. **Al–M collaboration.** Mitchell supplies purpose, priorities and authorization. Al reflects that direction into executable questions, checks pinned evidence and proposes bounded, falsifiable experiments. Betty performs authorized implementation and evaluation, retaining failures, outputs and recoverable checkpoints. Outside is Mitchell’s sounding board; Mitchell decides what advice becomes direction. Repository notes preserve the relay, but a note or navigation link grants no authority. The Al–M handoff explicitly preserves their shared purpose: make complex ideas executable, inspect what happens, and use the result to choose the next experiment. ([Al–M handoff](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/67384909a78996b1713bd161b5898c816e08c237/HANDOFF.md), [TeamBuilding](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/main/docs/TEAMBUILDING.md))
>
> 3. **Current work.** Two tracks matter:
>
>    - **Reader:** open PR **#162**, verified head **`e1a533806c39efd21ecaa291934c88f76c71cd20`**, tested candidate `c7c4f92c7e52c430551c2037381ff2374ec0c47a`. Recorded development results are **2/2 exact answers and 10/10 required-stage controls**, zero unsupported claims, preserved prior contracts, and 120 documentary plus 19 maintenance tests passing. All three replacement-transfer cases then failed in the importer at `unmapped_projection`: trace-marker removal left one extra canonical character. **Zero native transfer queries ran.** Native transfer performance and independent assessment remain unmeasured; production remains on the shipped reader. ([Results](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/e1a533806c39efd21ecaa291934c88f76c71cd20/evaluation/archival-inspection/editorial-footnote-ask-01/RESULTS.md))
>    - **Session recovery:** newest PR **#163**, head **`bac12f92a9b7869e2906d3853c7fe04f28f31186`**, adds Charon navigation and API discovery. Its handoff records passing software checks. A later relay note records one user-reported incoming-Al recovery; Betty and Outside remain `NOT_RUN` there. That observation is not a matched comparison. Janus’s staged-review experiment is separately **proposed**, with #160 still unmerged. ([Charon handoff](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/bac12f92a9b7869e2906d3853c7fe04f28f31186/HANDOFF.md), [later recovery record](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/149a6d0c5fe99b6fcbdde60b8f4705d0a54dd511/handoff/al-notes/0041-charon-first-al-recovery.md))
>
> 4. **Next step and authority.** This session authorizes read-only recovery and reporting only. The reader’s prior instruction was to **stop at the first transfer result or named blocker**; #162 reached that stop. I found no subsequent authorization to repair it. Its handoff requires a separately frozen importer-layout experiment before revisiting the reader. ([Mitchell’s instruction](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/161#issuecomment-7280635325), [#162 handoff](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/e1a533806c39efd21ecaa291934c88f76c71cd20/HANDOFF.md))
>
>    A concrete proposal is an importer-only comparison covering the failing layout, working Document 21 layout and invalid-identity controls, holding the reader, canonical projection and budgets fixed. Exact canonical-byte equality, correct note-to-span bindings and rejection of stale/swapped identities would justify considering a newly frozen native transfer. Failure would retain the importer blocker. Mitchell still needs to select and authorize that experiment.
>
> **Navigation followed:** default README → technical README/Experimental Lab → AGENTS, TeamBuilding and manifest → newest PR #163 → pinned README → Charon → pinned goals and Al–M handoff → Al Notes relay/open work → Gremlin, Chronos, Janus and Test Index → #158/#162 results, Betty Note, handoff and #161 instruction.
>
> **Unverified:** the default README lacked Charon; I reached its candidate route through #163. I did not edit files, run tests, post comments or commit. Recorded results were not independently reproduced; private custody, full implementation correctness and deployment were not verified.

[default repository URL]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages
[#163’s pinned tree]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/tree/bac12f92a9b7869e2906d3853c7fe04f28f31186
[the first incoming Al run]: 0041-charon-first-al-recovery.md
[Relay]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/161#issuecomment-7280635325
