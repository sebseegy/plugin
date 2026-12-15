# monday-formulas — confirmed release changelog

Dated log of confirmed Formula column changes, newest entry first, fed
automatically by `weekly-pulse` each time it runs. Covers new supported
functions, changes to existing function behaviour, expanded column-type support
(e.g. formula now works on mirror/connect-boards columns), and confirmed bugs
or regressions in formula evaluation.

## 2026-12-11 to 2026-12-15

- **Formula over rollup — Release Board says fully released, all tiers (B, one source, not tested)** — Formula columns can read rollup values on multi-level boards. Check on the account before relying on it; mirror-over-rollup is not covered.
  Source: https://monday.monday.com/boards/18432545655/pulses/13275637752

## 2026-10-19 to 2026-10-26

- **Fix: formulas incorrectly validated hidden select values** — rolling out; 100% in EU/AU/IL, 50% US (25 Oct). Relevant when a client saw formula errors after hiding status/dropdown labels (grade C/D, unverified).
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13378680910)

