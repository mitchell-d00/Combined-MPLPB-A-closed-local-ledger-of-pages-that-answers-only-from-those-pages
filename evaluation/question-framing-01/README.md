# Source-question framing repair

Last reviewed: 2026-12-27.

The [repair report](REPORT.md) compares one bounded native wording fix against the unchanged, corrected Cryptid/Bunyip/BB inputs. Bunyip exact matches improve216/306 →274/306 and positive misses80 →20. Cryptid remains270/280; BB retains1,800 exact field values/citations and800 controls. Twelve positive classification answers remain failed by the frozen literal grader; first failures and the narrower guard correction remain retained.

Run `python -m unittest tests.test_source_question_framing -q`. Inspect [the summary](SUMMARY.json), [paired changes](PAIR_AUDIT.json), [posthoc flag audit](FLAG_AUDIT.json), and [packet receipt](PACKET_RECEIPT.json). The [component packet](../../handoff/question-framing-01.zip) includes both raw candidate replays and the earlier frozen expansion evidence. Verify it with [the checker](VERIFY_EVIDENCE.py) before reading its results. This is known-case component evidence, not independent or full-system qualification.
