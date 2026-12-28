# Revisiting historical D% stress results

Last reviewed: 2026-12-28.

Read the [scoped report](REPORT.md), [summary](SUMMARY.json), [paired outcomes](WEAKNESS_PAIRS.json), [matcher coverage](ORIGINAL_MATCHER_COVERAGE.json), [expanded acceptance](EXPANDED_PUBLISHED_ACCEPTANCE.json) and [certificate diagnosis](CERTIFICATE_SHAPE_AUDIT.json).

The original 4,096 cases now yield767 exact matches (formerly 657),120 supported/unscored and375 misses, with 2,834 refusals retained. The expanded1,000 cases retain 580 refusals and return 275 source-supported positives; that is not a newly verified original-key completeness score. Its published legacy reported-certificate check remains 0/21 due to an added field; the posthoc diagnosis does not regrade it. No native change or whole-system/assisted performance claim.

The [packet receipt](PACKET_RECEIPT.json), [component ZIP](../../handoff/dpercent-revisit-01.zip), [integrity checker](VERIFY_EVIDENCE.py) and [reproduction notes](REPRODUCE.md) retain original failures and custody limits. Keys/private material are excluded from the new packet.
