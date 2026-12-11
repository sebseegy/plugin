# Alternatives: goal → architecture patterns

Start from the goal (G#), not the feature. Each pattern lists what it costs.
Matrix IDs refer to `capability-matrix.md`.

## Pattern catalogue

### P0: MLS board / MLS project (the baseline being challenged)
One board, up to 5 levels, native rollups, Gantt hierarchy, dependencies at any level.
**Best for:** a single complex plan per board (≤ ~3–4k items with headroom), Gantt-centric planning, manual updates, light automation.
**Costs:** SCL-01, AUT-01/02/06, DSH-02, VIEW-01/02, CAL-03/04, PRT-01, AI-01, STR-03.

### P1: Groups + items + classic subitems ("3 effective levels")
Groups = phases/workstreams · items = deliverables/tasks · subitems = steps.
**Meets:** G1 up to 3 levels, G2 via "Show summary on parent item" (sum/avg/median/min/max) or the Rollup Subitems app (S45), G7 (full item automation + subitem recipes), G8 (widgets can separate items and subitems), G10 (10k–100k items).
**Costs:** subitems have their own column set (two schemas to maintain). No subitem-to-subitem nesting. Subitem automation coverage is still narrower than item coverage. Group-level rollup only via the group summary row.
**Use when:** the client's "level 4–5" is really checklist detail, or the third level is a phase that never needs its own status/owner/dates.

### P2: Two (or three) connected boards, one per unit type
e.g. *Deliverables* board (items + subitems) ⇄ *Tasks* board (items + subitems), linked by Connect Boards, with Mirror rollups.
**Meets:** G1 (4 effective levels: D-item → D-sub → T-item → T-sub, or cleaner: Deliverable → Task → Step), G5 (each level gets its own columns, automations and permissions), G7, G8 (per-board widgets give clean level counts), G9 (board-level permissions per level), G10 (each board has its own item budget).
**Costs:** Mirror aggregation is display-only (formulas over mirrors are limited). Gantt and dependencies don't span boards (dependencies are same-board). Users navigate two boards. More build effort.
**Use when:** levels are *different entity types* (Fund > Investment > Task, Programme > Project > Task), or reporting/permissions differ by level. This is the "one board per unit type" principle from monday-solution-architecture.

### P3: Portfolio → Project boards → items → subitems
Portfolio item = project; project board items = tasks; subitems = steps; groups = phases.
**Meets:** G1 (4–5 effective levels across objects), G2 (portfolio rollups from projects), G4 at portfolio level, G6 (project templates / managed templates on classic boards), G10.
**Costs:** cross-project dependencies are limited. Portfolio limits apply (200 projects standard; Portfolio at Scale is beta, and classic projects can enrol today, unlike MLS per PRT-01). The deepest task tree is still 2 levels per project board.
**Use when:** the client's "top level" is actually a *project* or *programme*. This is the most common mis-framing.

### P4: Flatten + WBS code + grouping
All work as items. A WBS code column (1, 1.2, 1.2.3) plus a Parent connect (same-board connection) or text, then group/sort by phase.
**Meets:** G3 (dependencies and critical path on items, the most mature path), G7 (full item automations), G8, G10.
**Costs:** no visual nesting on the table. Rollups need formulas, automations or an app. Discipline is needed to keep codes right.
**Use when:** a scheduler/PMO mindset (MS Project / P6 refugees) needs CPM on deep tasks with heavy automation.

### P5: Vibe app (or custom widget) tree overlay on P1/P2/P3
Keep data in scalable classic structures. A Vibe app renders the nested tree, rollups and exec views.
**Meets:** G4 (one place to see the whole tree), exec reporting, and scale beyond the MLS cap (a retail build that hit 5k took this route, S43).
**Costs:** app build and maintenance (route through monday-vibe / vibe-board-builder). Edits happen in the app or the boards, so permissions follow the boards.
**Use when:** the real requirement is *visualising* deep hierarchy, not storing it in one board.

### P6: Checklist / item updates / doc for the deepest level
The Checklist column or doc blocks inside the item for granular steps.
**Meets:** G1 where the lowest level is ticks, not managed work.
**Costs:** not reportable, not automatable, no owner or dates.
**Use when:** level 4–5 has no owner, date or status of its own.

### P7: Third-party "unlimited subitems" apps (S44)
**Meets:** G1/G4 inside monday UI.
**Costs:** data model and storage live outside native columns. Weak or no native automation, dashboard and API parity. Security/GDPR review needed. Vendor dependency. **Last resort**; flag it in the proposal.

## Goal → default recommendation

| Goal | Strongest native option | Runner-up | MLS rating |
|---|---|---|---|
| G1 Deep WBS (≥4 managed levels in one plan) | **P0 MLS** | P3 or P2 | ✅ native |
| G2 Rollups (dates, status, numbers) | **P0** (status/date/timeline/number sum-min-max) | P1 summary-to-parent (adds AVERAGE) | ✅, but no AVERAGE (CAL-03), not usable in formula/mirror (CAL-04), not as automation condition (AUT-01) |
| G3 Dependencies / critical path at depth | **P0** (Gantt + any-level dependency) | P4 | ✅ (watch SCL-04) |
| G4 See whole tree in one place | P0 | P5 | ✅ (no expand-all, STR-09) |
| G5 Different entity types per level | **P2** | P3 | ❌ shared columns (STR-04) |
| G6 Templated project creation (automated) | **P3** with classic templates | P1 + item templates | 🟡 (AUT-06, PRT-02) |
| G7 Automations at every level | **P1/P2/P4** | – | 🟡 duplicate per level, rollups trigger-only (AUT-01/02/03) |
| G8 Level-specific reporting | **P2** | P1 | 🟡 needs Type column filter (DSH-02/03) |
| G9 Level-specific permissions | **P2** | – | ❌ (PRM-01) |
| G10 Scale > ~4,000 items per plan or fast growth | **P1/P2/P3** | P5 overlay | ❌ (SCL-01) |
| Kanban / Forms on sub-levels | P1/P2 | – | ❌ (VIEW-01/02) |
| AI Autofill on tasks | P1/P2 | – | ❌ (AI-01) |
| Portfolio >200 projects now | P3 classic + PAS beta | – | ❌ until PAS GA (PRT-01, internal) |

## Hybrid that often wins
**P3 + P0 selectively:** a classic portfolio and classic project template for most projects, and an MLS project only for the 5–10% of projects that need a deep engineering/regulatory WBS with Gantt critical path. Keep those projects out of any portfolio that needs PAS until MLS support reaches GA.
