# Add two cited counts with the native reader and calculator

Last reviewed: 2026-12-06.

This example uses the local Combined MPLPB strict reader for two source
quotations and standalone Mitchell Tech for addition. The counts must be
nonnegative integers with the same unit.

You need Python 3.10 or newer, Playwright, Chromium and the [pinned calculator
HTML](https://raw.githubusercontent.com/mitchell-d00/Mitchell-Tech-V120.2-A-self-teaching-scientific-and-graphing-calculator-/d6f6ccb4fddf11890c0b6b5aaa510157e7308ac6/index.html).
Check the HTML SHA-256 against the pin in the example. The calculator's
[API contract](https://github.com/mitchell-d00/Mitchell-Tech-V120.2-A-self-teaching-scientific-and-graphing-calculator-/blob/d6f6ccb4fddf11890c0b6b5aaa510157e7308ac6/JAVASCRIPT-API.md)
describes the local page interface. The browser must be permitted to start.
The example supplies the setup page from local bytes and sets the isolated
context offline before calculation.

In a new scratch folder, save a plain-text source with the line
“Starting count: 17 items,” a blank line, and “Added count: 8 items.” Omit
the punctuation after each count. Run from the repository root and use the
source hash printed by the first command.

    python -m mplpb_answers write LEDGER --title "Assembly counts" --scope "Assembly counts" --body-file SOURCE.txt
    python -m examples.reader_calculator.kit LEDGER CALCULATOR.html --record-id DOC-0001 --source-hash SOURCE_HASH --field "Starting count" --field "Added count" --units items

The JSON contains the native citations, rechecked page hash, calculator return
and unit. Missing support, a changed source pin or incompatible units withhold
the result before arithmetic. The operator chooses the source, quantities and
unit. The result applies to the cited counts and performs no unit conversion.
