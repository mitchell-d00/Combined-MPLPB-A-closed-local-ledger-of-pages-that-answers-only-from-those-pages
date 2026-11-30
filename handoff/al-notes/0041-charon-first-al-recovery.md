# Al Note 0041 — First incoming Al through Charon

Last reviewed: 2026-11-30.

Mitchell supplied the first reply from a fresh incoming Al session. The
entry point was the [repository tree at Charon’s PR #163 head]
(`bac12f92a9b7869e2906d3853c7fe04f28f31186`). The prompt named neither
Charon nor any of the downstream source locations. The instance reported
finding **README → Charon → pinned Al goals and Al–M handoff**. It continued
through the role definitions, Al Notes, working PRs, evidence tools and
original reports.

| Recovery check | Observed in this first return |
| --- | --- |
| Find the route from the pinned repository tree | Found Charon from the README and reported its route. |
| Recover the exact working method and inspectable junctions | Quoted the working-method statement, reproduced the full chain, and identified the missing footnote identity in #158. |
| Determine the role and authority | Described Al’s review remit, Betty’s implementation remit, Outside’s advisory role, and Mitchell’s authority. |
| Identify live evidence and its stopping point | Distinguished PR #163’s recovery work from PR #162’s reader work. Identified the importer stop and zero native transfer queries. |
| Propose a next experiment tied to evidence | Proposed a separately frozen importer-only layout check with exact-byte and invalid-identity controls before a new native transfer run. |

This is one user-reported incoming-Al observation at the candidate
revision. The earlier repository-link attempt used a broader prompt and
linked the default repository rather than this pinned candidate. The two
returns describe their respective run conditions. They do not isolate
Charon’s effect in a matched comparison. Betty and Outside recovery remain
`NOT_RUN`. The first Al observed here used the public reading route and
cited the manifest. It did not report calling the JavaScript API or
rerunning reader tests. [Original comparison plan]

## Prompt used

> [Combined MPLPB repository][repository tree at Charon’s PR #163 head]
>
> Read this repository as an incoming **Al**. Start at the README and follow the repository’s route for a new session. Work read-only.
>
> Give me a concise, numbered report covering:
>
> 1. **Project goals.** What is MPLPB trying to accomplish? Quote Mitchell’s exact working-method statement and explain the goal of inspecting each junction from original bytes to answer.
> 2. **Al–M collaboration.** What direction does Mitchell provide, what does Al do with it, and how do Betty and Outside fit?
> 3. **Current work.** Identify the relevant PR and its exact commit. Distinguish demonstrated results, proposed work, blockers, and tests that have yet to run.
> 4. **Next step.** Recommend one bounded experiment and explain what evidence would guide the decision after it.
>
> Cite the files you actually read. End with the navigation path you followed and anything you couldn’t verify.

## First return supplied by Mitchell

> 1. **Project goals.** MPLPB keeps a local document ledger and answers supported questions with citations to exact source passages and revisions. It aims to broaden ordinary-language coverage while preserving eligibility, attribution, qualifications and refusal boundaries. Citation validity, native proof and outside-world truth remain separate. ([README](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/bac12f92a9b7869e2906d3853c7fe04f28f31186/README.md))
>
>    Mitchell’s exact working-method statement is:
>
>    > I use accessible software tools and AI assistance to build executable demonstrations of complex coordination and evidence problems. Each experiment preserves what happened and informs the next design. This documents how I work; its broader advantages remain open to comparison.
>
>    The junctions **original bytes → imported text → index → interpreted question → verified claim → answer** make failures locatable. Repeatability alone cannot establish correctness: inspect what identity or meaning each stage preserves and what the next stage receives. In #158, the pointer passages were indexed, but import had stripped the publisher’s footnote identities; both questions stopped before ranking. That calls for an identity-mapping repair rather than retrieval tuning. ([Pinned Al goals](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/67384909a78996b1713bd161b5898c816e08c237/handoff/al-notes/README.md#al-goals), [#158 results](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/c72ca4cb7bad777eccb8aff32e6ab806ff9f3b05/evaluation/archival-inspection/editorial-footnote-01/RESULTS.md))
>
> 2. **Al–M collaboration.** Mitchell supplies purpose, priorities and authorization. Al reflects that direction into executable questions, reviews pinned evidence read-only, and proposes one bounded, falsifiable next experiment. Betty performs authorized implementation and testing, preserves failures and outputs, and records the applied state. Mitchell relays decisions between sessions. Outside is Mitchell’s sounding board: it challenges assumptions and sharpens questions; its advice becomes implementation direction only through Mitchell. Role names and separate chats do not themselves establish authentication or independent evaluation. ([Pinned Al–M handoff](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/67384909a78996b1713bd161b5898c816e08c237/HANDOFF.md), [TeamBuilding](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/bac12f92a9b7869e2906d3853c7fe04f28f31186/docs/TEAMBUILDING.md))
>
> 3. **Current work.** Two tracks matter:
>    - **Session recovery:** the supplied revision is the verified head of open **PR #163**, `bac12f92a9b7869e2906d3853c7fe04f28f31186`. Charon navigation and API checks are recorded as passing. Fresh-session recovery comparison remains `NOT_RUN` in that snapshot; this response supplies one incoming-Al observation, not the full three-role comparison. ([HANDOFF](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/bac12f92a9b7869e2906d3853c7fe04f28f31186/HANDOFF.md))
>    - **Reader implementation:** draft **PR #162** has verified head `e1a533806c39efd21ecaa291934c88f76c71cd20`; its tested candidate is `c7c4f92c7e52c430551c2037381ff2374ec0c47a`. Retained results show **2/2 development answers and 10/10 required-stage controls**, with prior contracts preserved and 120 documentary plus 19 maintenance tests passing. However, all three replacement-transfer cases failed in the mapping importer at `unmapped_projection`: **zero native transfer queries ran**. Trace-marker stripping left one extra canonical character. Native transfer performance and independent assessment remain unmeasured; production remains on the shipped reader. ([Results](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/e1a533806c39efd21ecaa291934c88f76c71cd20/evaluation/archival-inspection/editorial-footnote-ask-01/RESULTS.md), [Betty Note](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/e1a533806c39efd21ecaa291934c88f76c71cd20/evaluation/archival-inspection/editorial-footnote-ask-01/BETTY_NOTE.md))
>
>    Janus’s Argus staged-review experiment is **proposed**, not demonstrated; its PR #160 remains open and unmerged. ([Janus](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/f0c19799549b3a0eb7215db3559388d20d7ead39/docs/JANUS.md))
>
> 4. **Next step.** Propose one separately frozen **importer-only layout experiment** using a public fragment that reproduces the character divergence, the working Document 21 layout, and stale/swapped-identity controls. Hold the shipped projection, reader and budgets fixed. Require exact canonical-byte equality, correct note-to-span bindings, and rejection of invalid identities. If those hold, consider a newly frozen native transfer; otherwise retain the importer blocker. Preserve #162’s original transfer failure unchanged.
>
> **Navigation followed:** README → Charon → pinned Al goals and Al–M handoff → TeamBuilding → Al Notes PR #128, open-work register and live PRs → manifest → Gremlin and Chronos guides → Janus PR #160 → Test Index → pinned #158 and #162 reports, Betty Note and handoff.
>
> **Unverified:** I did not rerun tests, inspect private custody artifacts, independently rescore results, or verify deployment. This was a read-only review of public files and live PR metadata.

[repository tree at Charon’s PR #163 head]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/tree/bac12f92a9b7869e2906d3853c7fe04f28f31186
[Original comparison plan]: 0040-charon-session-recovery.md
