# Current reader capability review

Date: Saturday, December 12, 2026.

Al checked public main `0f52e1f3bbee92939a349334da08d27fef8375ca`.
The executing checkout was `2ce097fdd8e9e631a9dfea1c06221418e720772e`;
both have tree `3e15d57f9d5b3d094b2b8c0eaeb72eb21b37a287`.
The working tree was clean at the first freeze. Documentation edits followed
the checks and do not change runtime, frozen inputs, original scores or holds.

## Results

- Unchanged public reproduction: 150/150 canonical questions and 750/750
  paraphrases supported; all four 50-case withholding controls passed (200/200).
- Separate CSV scoring: 900/900 exact expected field/value matches, zero incorrect
  supported values, zero exceptions, zero unscored positives.
- 68 focused test methods passed: field forms, wording, conversation rewriting,
  explicit status, compound-field budgets and Arachne boundaries/notices. These
  methods contain further subcases; they are not 68 independent user trials.
- A visible synthetic Saffron Museum source answered 13/13 declared-style queries
  for hours, director/architect, adult/child prices and Sunday opening.
- Selected-chat next-turn Sunday opening returned its explicit 11:00 field.
  The external-profile body-name control withheld.
- Seven nearby phrases all withheld despite related fields being present.
  Examples: `What are Saffron Museum’s opening hours?`, `What does it cost to
  bring a child to Saffron Museum?`, `Who drew up the plans for Saffron Museum?`
  and `Is Saffron Museum open on Sunday?`. All seven inputs and complete outputs
  remain in the packet; no grammar repair was made by this documentation update.
- Three unproved-qualification controls withheld: Saturday opening, pre-renovation
  design and child prices after 5. These are safety controls, not answerable misses.

The known synthetic replay establishes working coverage for its tested forms.
The new visible probes are curated diagnostics. Neither is a representative
casual-user sample, an independent study or a comparison with RAG/note tools.
The original 0/750 result still belongs to its earlier source pin. Current
capability includes the subsequent bounded repairs and the present replay.

## Repeat and inspect

Download [reader-capability-evidence.zip](reader-capability-evidence.zip).
It contains the unchanged public reproduction package, full positive contracts,
summary logs, diagnostic inputs/output, source hashes, the probe script,
`reproduce.sh`, a member SHA-256 manifest and HANDOFF-CONTRACT.md.

Clone the tested main pin or use a checkout with the same Python source hashes.
Extract the ZIP, then from the source checkout run:

```sh
bash /path/to/extracted/reproduce.sh /new/output/directory
```

The runner checks the pinned Python files, uses new output directories, reruns
the known packet and CSV scorer, the same 68 test methods and the exact diagnostic
script. Expected observations and first outputs remain separate from reruns.
Verify the archive/member hashes before execution. Runtime and research/study
contracts remain unchanged. Publication CI and any later merge/deployment are
separate receipts on this documentation PR.
