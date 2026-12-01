# MPLPB

Last reviewed: 2026-12-01.

**MPLPB** stands for **Multi-Platform Linked Public Building**. Mitchell D.
McPhetridge began by linking work across public web platforms. Each paper did
a job of its own and gave someone a place to pick up the work. The book
*Continuity Without Memory* brought those papers together, and the early MPLPB
repositories put parts of the method into runnable form.
[Original paper](https://github.com/mitchell-d00/Multi-Platform-Linked-Public-Building-as-a-Cognitive-Strategy-/blob/9dcc77d0729e07eb5441db305d8ead305ec05b9f/CORPUS/05-Public-Building/Multi-Platform-Linked-Public-Building.md)
· [Book manuscript](docs/sources/Continuity_Without_Memory_manuscript.md)
· [Earlier implementations](parts/README.md)

**Combined MPLPB** carries that pattern into linked modules. The local ledger
keeps documents and revisions, and the strict reader checks what the text
supports and cites exact passages. Other parts track events, guide new sessions,
and make the public research record browsable. Together these parts make up
Combined MPLPB.

Each module has a job and a boundary so people can use parts on their own,
combine them, or leave them out where dependencies allow. Gremlin maps the
seams where parts connect and shows what each depends on. The public record
links the work back to its evidence, so someone else can inspect what happened
and pick up the work. [Gremlin relationship map](docs/gremlin/MAP.md)

Argus is one example. Its chunk navigation preserved the tested results and
missed its speed target. The work led to Argus Eyes, with a merged check that
flags stale evidence links in Gremlin and separate research trials that test
how Eyes help people follow evidence in the reader and other parts of MPLPB.
[Argus results](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/147) · [Gremlin check](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/172) · [Reader Eye trial](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/176)

[Open the browser app](https://mitchell-d00.github.io/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/)
· [Installation choices](docs/INSTALLATION.md) · [User guide](docs/MPLPB.md)

## Choose a route

**Use, Experiment, Look** makes a sprawling lab approachable. You can try the
tool, dig into how it works, or just follow the evidence. Each route starts
with what the reader came to do.

- **Use** · [Shamash — Read the Ledger](docs/MPLPB.md) to install MPLPB, import documents, and check citations.
- **Experiment** · [Enki — Build the Ledger](docs/EXPERIMENTAL_LAB.md) to implement changes, run experiments, and extend the tooling.
- **Look** · [Nabu — Explore the Record](https://nabu-observation-index.games-inc-5395.chatgpt.site/) to follow what happened and inspect the evidence.

<a href="https://nabu-observation-index.games-inc-5395.chatgpt.site/"><img src="docs/assets/nabu-tablet.webp" alt="Cuneiform tablet illustration for Nabu" width="440"></a>

[Inspect the evidence](docs/TESTING_APPARATUS.md) for frozen tests, results and custody. [Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

[Responsibility and distribution map](docs/RESPONSIBILITY_BOUNDARIES.md) · [Component map](docs/COMPONENT_MAP.md)

## The reason for this research

Walking the three paths lets you see whether information survives as MPLPB
evolves under its own rules. The ledger keeps working, repairs change what
it can do, and receipts preserve the source, revision, and limits of each
result. Every experiment has a stopping point. Its results and failures
give the next one a place to start. That is why the research continues.

## What can I do today?

- **Ask about supplied documents.** Get cited answers for supported question forms.
  Ordinary wording can still miss an answer that exists in the source.
- **Keep documents and revisions.** Stored records support continuity; a later
  session must retrieve them to use them.
- **Inspect uncertainty.** See checked parts, competing evidence and unresolved
  questions. A source statement is not an independently verified fact.
- **Use local tools.** Choose the browser, Python command line or desktop
  application. Optional model assistance has separate labels and requirements.

The reader uses finite rules. Citation validation checks the quoted span
against eligible source bytes at the cited revision. Native proof checks
whether the passage supports the claim under the reader’s rules. Outside-world
truth requires independent evidence.
[Capabilities and limits](docs/MPLPB.md#answers-and-their-limits)

## Try it in 30 seconds

1. [Open the browser app](https://mitchell-d00.github.io/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/), choose **Chat logic · synthetic facts**, then open **Ask**.
2. Select **Strict: only supported source statements**. Type **What is Dungeons and Dragons?** and submit it with **Ask**.
3. Choose **Read source and sealed metadata** under the answer. The passage identifies it as a tabletop RPG. Close the source and ask **What time does the museum close?** to see **No supported answer**.

The app initially needs internet access to load. Its bundled example pages are
synthetic demonstration material. [Browser and offline options](docs/INSTALLATION.md)

**Your documents.** Select **Use my documents**, then [create a collection and review your own text](docs/MPLPB.md#how-to-add-documents).

## Try it from the terminal

In a new, empty directory on macOS or Linux, use Python 3 with `venv` and pip:

<!-- quickstart:start -->
```sh
python3 -m venv .venv
. .venv/bin/activate
python -c "import urllib.request; urllib.request.urlretrieve('https://mitchell-d00.github.io/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/downloads/mplpb-native.zip', 'mplpb-native.zip')"
python -m zipfile -e mplpb-native.zip mplpb-native
python -m pip install --no-index mplpb-native/combined_mplpb-2.1.0rc1-py3-none-any.whl
mplpb-combined write demo-ledger --title "Museum hours" --scope "museum hours" --body "Name: Riverside Museum

Opening time: 09:00."
mplpb-combined ask demo-ledger "What time does Riverside Museum open?"
mplpb-combined ask demo-ledger "When does Riverside Museum close?" --record-id DOC-0001 --field "Closing time"
```
<!-- quickstart:end -->

`--body` takes plain text. A blank line keeps the name and opening time in
separate paragraphs so the reader can verify both fields. `--title` and
`--scope` supply metadata. The closing-time command checks a specific field
with `--record-id` and `--field`.

Expected answer lines (the command also prints diagnostic and source-scope notes):

```text
SUPPORTED ANSWER
Museum hours

  Name: Riverside Museum
  Opening time: 09:00.
```

The final command instead begins:

```text
NO SUPPORTED ANSWER
Not in the corpus.
```

That refusal exits with code **3**; the supported answer exits with **0**.
The write command reports `wrote DOC-0001` plus its file and content hash.
[Exact clean-install transcript and verification](evaluation/newcomer-navigation/README.md)
· [Windows and other installation options](docs/INSTALLATION.md)

## Follow an answer to its source

The opening-time answer in **DOC-0001** quotes the name and time from the
body. To inspect the citations, add `--json`.

```sh
mplpb-combined ask demo-ledger "What time does Riverside Museum open?" --json
```

Each entry in `answer_contract.claims[].citations[]` includes a quote, source
identifier, revision hash and text coordinates. The browser shows supporting
passages with its answer. [Adding documents and inspecting citations](docs/MPLPB.md)

## Limitations and evidence

Complete answers cover the obligations the reader checked. Partial answers leave
named parts unresolved. Conflicts preserve competing source claims. Refusals can
mean missing evidence **or a reader limitation**; inspect the source when it matters.

Experimental results apply to their tested cases. Detailed measurements, version
pins and remaining misses live in the [Test Index](docs/TEST_INDEX.md), the
authoritative test inventory, and its linked reports. Human onboarding execution
is still **NOT_RUN**. [Current technical status](docs/CURRENT_STATUS.md)

For integration and review: [MCP](docs/MCP_AGENT.md),
[browser helper](docs/FREE_PUBLIC_HELPER.md), [reference corpus](reference_corpus/README.md),
[architecture](docs/PACKAGE_GUIDE.md), and [full technical reading guide](README-TECHNICAL.md).
Implementation files, commands and retained evidence remain at their existing paths.

<a id="combined-mplpb"></a>
<a id="deterministic-training-loop"></a>
<a id="train-a-rule-with-the-coordinator"></a>
<a id="how-it-decides"></a>
<a id="advanced-mplpb"></a>
<a id="train-a-deterministic-rule"></a>
<a id="work-with-your-own-material"></a>
<a id="directions-for-an-ai-to-inspect-the-full-combined-mplpb-package"></a>
<a id="read-in-this-order"></a>
<a id="open-the-actual-modules-and-tests"></a>
<a id="verify-these-boundaries-in-code"></a>
<a id="research-and-development"></a>
<a id="contributor-coordination"></a>

Earlier technical sections are preserved in [the technical README snapshot](README-TECHNICAL.md).
