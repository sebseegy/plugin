# monday-solution-architecture — confirmed release changelog

Dated log of platform releases relevant to solution design, newest entry first,
fed automatically by `weekly-pulse` each time it runs. Covers new column types,
board-level features (hidden columns, import changes, view improvements),
cross-board capabilities, integration releases, and anything that changes how
a solution should be architected — including features that lift previous
workarounds or constraints.

## 2026-12-01 to 2026-12-11

Enablement and support (B) where noted; digests (C, unverified) otherwise.

- **Views Management — full release (B)** — View creators and board owners set who can see a view and who can edit its setup (public, specific members, only me). Up to 100 public views per board; private/restricted views have their own limit. Replaces the Alpha entry of 19 Oct.
  Source: #cco-enablement-updates 3 Dec ; https://monday.monday.com/boards/9970212055/pulses/13706757069
- **Item page views work like board views (B)** — Reorder, duplicate, pin, hide; Pin replaces Favorites/Default and only board owners pin (applies to everyone); Manage view sets see/customize access; Updates, Activity Log and Files tabs can be pinned/reordered/hidden but not renamed or deleted. Each tab has its own URL (C).
  Source: https://support.monday.com/hc/en-us/articles/41302171908242-The-Item-Page ; https://monday.slack.com/archives/CJWBFTNTU/p1796925104249419
- **Item view edit-vs-view permissions (C)** — Parity with board views.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13683005580
- **Rollup supports dropdown and person columns (C, gradual, Pro+)** — Full release expected Dec 2026; widens cross-board reporting.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13739464675
- **Managed templates sync automations to instances (C, Enterprise)** — Removes per-instance re-creation.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13683030713
- **Portfolio & Dashboard at Scale beta (C)** — Item-level widgets (Workload, Gantt, Timeline), chart/battery drill-down, mirror columns, duplicate a regular portfolio into a scale portfolio.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13704301924
- **WhatsApp Business in monday CRM (B, beta)** — Read-only sync of chats to the contact/lead/deal timeline; each rep connects their own number.
  Source: https://support.monday.com/hc/en-us/articles/41299317662866-WhatsApp-integration-in-monday-CRM
- **Standalone files in the workspace left pane (C, internal only)** — Not client-facing yet.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13728277296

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
