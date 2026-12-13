# Reproduce inventory coverage

Last reviewed: 2026-12-13.

From the tested source checkout:

    d=docs/clio/audits/themis-inventory-coverage-01
    python -m tools.themis_acceptance accept "$d" /tmp/themis-coverage-new.json
    python -m unittest tests.test_themis_acceptance -v

Use new output paths. The evidence ZIP includes the tracked candidate and its
source pins. Verify the published SHA-256, CRC and all manifest entries. From
the extracted evidence root, run the included replay-coverage.py with the path
to the extracted source and a new output directory. This reproduces the exact
Al inputs, coverage-bound versions and saved fresh capture without API access.
Use the original tested source pin to replay the original 33 expectations.

A new audit declares its repository, start and boundary. The collector emits
that declaration and a complete observation. Set facts.inventory to the
declaration and facts.before and facts.after to the two snapshot objects.
Each snapshot includes an explicit standalone-issue map, which can be empty.
Retain the authority and byte verification records for each evidence pin.
