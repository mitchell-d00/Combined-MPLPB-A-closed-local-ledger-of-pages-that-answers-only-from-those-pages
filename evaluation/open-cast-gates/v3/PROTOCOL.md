# Open Cast-and-gates: complete authorized-sharing delivery

Frozen 21 December 2026 before execution. Open, author-directed software check.

All nineteen cases and expected outcomes are byte-identical to the original
cases.json. The original protocol and V2 host-grant correction still apply.
V1 retained13/19 with six visibility-grant setup errors. V2 stopped before
any case because its version directory lacked cases.json. Both first stops
remain at their commits and output directories; neither is a native runtime repair.

This version includes and freezes the effective v3/cases.json file. Its source
wrapper is identical to V2 except the selected version directory and this
packaging description. The host grant still only adds Betty share_with Al;
Al remains read-only, Outside remains uncredentialed, and native code is unchanged.

Run all nineteen original cases once into a new directory. Preserve every result
or error. An action result of failed/indeterminate must remain labelled that way.
A passing preservation case does not convert the failed action into a success.

Reproduce with:

```sh
python -m tools.open_cast_gates_v3 --output /tmp/new-open-cast-gates-v3-run
```

This is actual native file/state/permission execution with software Cast seats
and fresh local Python processes. It is not a fresh multi-agent AI Cast run,
independent evaluation, blind study or paragraph-accuracy comparison.
