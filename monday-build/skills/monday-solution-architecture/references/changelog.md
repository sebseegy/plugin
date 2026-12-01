# monday-solution-architecture — confirmed release changelog

Dated log of platform releases relevant to solution design, newest entry first,
fed automatically by `weekly-pulse` each time it runs. Covers new column types,
board-level features (hidden columns, import changes, view improvements),
cross-board capabilities, integration releases, and anything that changes how
a solution should be architected — including features that lift previous
workarounds or constraints.

## 2026-11-30 to 2026-12-01

Owner announcement (grade B) and board digests (grade C, unverified).

- **Numbers column: numeric separator settings (B)** — Choose thousands/decimal separators per column (1,000.00 vs 1.000,00) and hide the thousands separator. Removes the regional-format workaround.
  Source: #cco-enablement-updates 29 Nov 2026 ; https://monday.monday.com/boards/9970212055/pulses/13668744672
- **Item card: reorder fields independently of board column order (B)** — Drag and drop, native and mirror columns.
  Source: #cco-enablement-updates 29 Nov 2026 ; https://monday.monday.com/boards/9970212055/pulses/13668770907
- **Long Text rich formatting — internal only, not client-facing (C)** — Do not promise.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13652507978
- **Group item counts always visible; CJK text wrapping — Released (C)**.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13671471618 ; https://monday.monday.com/boards/18411697232/pulses/13637855219

## 2026-10-12 to 2026-10-19

- **Manage Views (per-view See/Edit access)** — Alpha with 25 accounts, planned for all tiers; first per-view access control. Possible future lift for "executive-only view" workarounds — not promisable yet.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13319893475)
- **Column header wrap (Single/Double/Triple height)** — released to all.
  Source: Slack #cco-enablement-updates (2026-10-15)
