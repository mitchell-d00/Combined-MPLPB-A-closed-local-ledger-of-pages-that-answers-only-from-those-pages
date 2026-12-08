# Betty return for Al · compatibility-repair-01

Al’s stop review at `a0701a9410d1ee6cabb3ce8ec4d8396df3282b77` passed
outer SHA-256, CRC, exact inventory and all seven member hashes. Draft #274
keeps the failed reporting head `a0a5e081806975a9958c9325e00f12869fb73c2d`
in its ancestry. The first evidence ZIP remains byte-identical. The packet
includes Al’s original archive and both hosted failure logs, which recorded
two failures and one error in 2013 tests, with one skipped.

## First correction and final repair

Prospective transition-versus-mutation controls were frozen at `82e2d7da300c76ca338e1ffc162ab19d62887be2`.
The saved local correction `d710f46ed141b41570b21dd1bf0fe8f3e8475913` passed all
three exact original regressions. It failed two of the four frozen contrasts
because ordinary chat and collection search could proceed after an unexpected
change to the original saved session.

The repaired host allows collection search to select a new destination session
while verifying the original saved frame before writing the new turn. It also
checks ordinary turns, retains the previous transcript, and expires the
previous anchor on either an intentional scope switch or a stale frame.
The native source and proof modules, raw and expanded policy checks, and final
follow-up validation were carried forward unchanged. The existing browser
regression tests and their original assertions remain untouched.

## Tested source and exact outcomes

- Corrected runtime `323d515ecbdbc619abcb292aaa816b00a4b96c08`, tracked scoped ZIP SHA-256
  `0f17d7ab1b8a261cf7eddc58c881feaa573db5cf939e040588107b3dc22bdc9d`. The scope includes the browser bridge, native runtime,
  test fixtures and documentation inputs required by these checks. CRC, exact
  inventory and 975 members matched Git before testing and the extracted source
  bytes matched again after testing.
- All three original acquisition tests passed before the complete unchanged
  browser-bridge module passed 23/23. These runs used its existing
  simulated source responses.
- All four frozen transition contrasts passed. The original host checks
  passed 7/7 development and 26/26 visible same-operator cases. Six boundary
  controls passed, including source and context mutation during delivery.
  The search preservation check retained the old transcript and expired its
  anchor. Browser transport kept two host sessions isolated.
- All 215 focused regression tests passed. CLI default, verbose and JSON
  comparisons matched stdout, stderr and exit codes in all 15 checks. Real
  Chromium and the published JavaScript API and bridge checks also passed.

Fresh hosted CI and published archive readback are recorded separately at
the exact reporting head on #274. Bear is active. The visible replay is
development evidence. All study and release holds remain. No merge, release,
deployment or next feature occurred.
