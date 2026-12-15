# MLS capability matrix

Snapshot: **2026-12-11**. Grades follow the plugin-wide scale in `weekly-pulse/references/audit/sources.md`: A = live schema / MCP / observed behaviour · B = official docs (support.monday.com, developer.monday.com) or monday staff/product owner confirmed · C = curated digest (ICs Product Updates board) · D = single field report, bot answer, IC list or community post, unverified. (Converted from the original 3-level scale on 2026-12-11: doc-only A → B, C → D.)
Source IDs resolve in `sources.md`. **Internal** = never quote to a client (bugs, flags, roadmap).
Effect: ➕ advantage vs classic boards · ➖ limitation vs classic boards · ⚖️ different, neutral.

## STR: structure, availability, migration

| ID | Fact | Effect | Grade | Source |
|---|---|---|---|---|
| STR-01 | Up to 5 levels: the level-0 item plus 4 subitem levels. Level-4 subitems can't have children. (The developer docs say "five layers"; same thing.) | ➕ | B | S1, S2 |
| STR-02 | Available on all plans for regular boards. Multi-level **projects** are Enterprise only, via the "Multi-level sub-tasks project" template. The older developer-doc copy says "project boards only". The support article (modified 2026-12-10) is newer, so trust it. | ⚖️ | B | S1, S2 |
| STR-03 | **New boards only. Existing boards and projects can't be converted.** Migration = batch-select → "Move to board". Unmapped columns are lost. | ➖ | B | S1 |
| STR-04 | **All levels share one column structure.** You can't have different columns per level, so level-specific columns show on every level (workaround: a "Type/Level" column to filter on). | ⚖️ (➕ simpler admin, ➖ distinct entity types) | B | S2; S9 |
| STR-05 | All levels live on the main board (one board ID). Classic boards keep subitems on a hidden subitems board. | ➕ | B | S2 |
| STR-06 | Deleting, archiving, moving or duplicating a parent cascades to all of its children. | ⚖️ | B | S1, S2 |
| STR-07 | A subitem can't be moved to a different group independently of its parent, and no automation can move a subitem. Suggested workaround: convert it to a parent, then move. | ➖ | B | S12 |
| STR-08 | Search and filter show a matching subitem with its full parent chain. | ➕ | B | S1 |
| STR-09 | No "expand all" toggle and no saved expanded state. Users expand item by item. Product is "considering" it. | ➖ (internal: roadmap) | B | S13 |
| STR-10 | Batch changes to a Timeline column fail on level-3 subitems (Status works). | ➖ Internal | D | S14 |

## SCL: scale

| ID | Fact | Effect | Grade | Source |
|---|---|---|---|---|
| SCL-01 | **5,000 items per board/project, counting all levels.** Classic boards: 10k (non-ENT) and up to 100k (ENT/CRM Pro, mondayDB). That's 2–20× less headroom. | ➖ (major) | B | S1; scaling-watch limits.md |
| SCL-02 | 750 subitems per level-0 parent across all levels (classic: 500 subitems per item, one level). | ⚖️ | B | S1 |
| SCL-03 | Field teams name the 5,000 cap as the #1 blocker. One retail client's range-review build hit it and moved to a Vibe overlay. | ➖ | B | S10, S11, S43 |
| SCL-04 | Critical-path highlighting failed to load on a ~3,000-item MLS board unless filtered. | ➖ Internal | D | S15 |
| SCL-05 | MLS project vs MLS regular board: no functional or performance difference, and a portfolio isn't required. | ⚖️ | D (bot answer) | S16 |

## CAL: rollups, formulas, mirrors

| ID | Fact | Effect | Grade | Source |
|---|---|---|---|---|
| CAL-01 | **Native rollup columns**: Status, Priority, Date, Number, Timeline, People, Dropdown. A parent is set to Done automatically when all its children are Done. Hovering shows the breakdown. | ➕ (major) | B | S1 |
| CAL-02 | Rollups take values from leaves only. Parent cells can't be edited, so there's no manual override at the parent. The API accepts the write and silently leaves the value unchanged. | ➖ | B | S1, S2 |
| CAL-03 | Rollup functions available: SUM, MIN, MAX, MIN_MAX, COUNT_KEYS, UNIQUE_VALUES, NONE. **No AVERAGE and no weighted rollup** (e.g. average % complete). Classic "Show summary on parent item" offers sum/average/median/min/max. | ➖ | A (schema 2026-12-11), B (field need) | S3, S9, S20 |
| CAL-04 | **Formula and Mirror columns can't use rollup values** (GA). Formula-over-rollup is in alpha (monday.monday + selected accounts since Sep 2026), not GA. **15 Dec 2026: the Release Board card "Formula over rollup" now reads Fully Released, all tiers (B, one source, not tested) — check on the account before repeating this limit; mirror-over-rollup is not covered by the card.** | ➖ (major) | B (GA gap, support doc); B (alpha, internal) | S1, S17 |
| CAL-05 | Date maths (e.g. start + duration → end, days between) across levels doesn't work by formula or automation. This has driven at least one churn-risk escalation. | ➖ | B | S17, S18 |
| CAL-06 | The Baseline/snapshot "difference" formula column isn't supported on MLS. | ➖ | D | S17 |
| CAL-07 | You can't group by a rollup column. | ➖ | B | S1, S9 |
| CAL-08 | Rollup columns can't be required. Required columns in general are listed as "not available" by an IC that went live. Column validation is still at effort-estimate stage (Nov 2026). | ➖ | B (rollup, support doc), B (general) | S1, S9 |
| CAL-09 | The **Progress Tracking column ignores a rolled-up Status**: the parent shows 0% even when every child is Done. No fix is planned. | ➖ | B (code-confirmed) | S19 |
| CAL-10 | The built-in Timeline on multi-level boards isn't a rollup by default. Timeline columns you add later are. Rollup can be disabled only on columns you add yourself. | ⚖️ | B | S1 |

## AUT: automations and workflows

| ID | Fact | Effect | Grade | Source |
|---|---|---|---|---|
| AUT-01 | **Rollup columns work as triggers only, never as conditions or actions.** An action writes only to the lowest-level subitems. | ➖ (major) | B | S1 |
| AUT-02 | Level 0 and levels 1–4 are separate trigger scopes ("Select a column" vs "Select a subitem column"). In practice you **duplicate automations per level**. | ➖ | B (rule, support doc), B (field pain) | S1, S9 |
| AUT-03 | "Find matching" blocks don't work as expected. "Find matching item" returns level-1 only. Use "Find matching subitem" → "Update subitem" ("Update item" doesn't work on subitems). | ➖ | B | S1, S21 |
| AUT-04 | Some recipes aren't supported (the platform flags them). "When column changes" fires on any rollup-affecting change, including adding or deleting a child. | ➖ | B | S1 |
| AUT-05 | "Create subitem under a subitem" depends on a gradual-release flag per account. Without it, the new subitem lands under the root parent. | ➖ Internal | B (code-read, medium) | S21, S22 |
| AUT-06 | **Workflows can't target a subitem tier when creating items**, so there's no automated templated creation that keeps a multi-level hierarchy. Workaround: duplicate a template item and move. Logged as a product request, with no plan. | ➖ (major for G6) | B | S23 |
| AUT-07 | Cascading relative dates + dependencies across newly created levels (create L1 at today + 2 days, then L2 at end of L1 + 4 days) isn't confirmed end to end. | ➖ | D | S22 |
| AUT-08 | Loops + MLS: undocumented. Known bug where subitem columns revert to item level inside loops. | ➖ Internal | D | S21 |

## DSH: dashboards and reporting

| ID | Fact | Effect | Grade | Source |
|---|---|---|---|---|
| DSH-01 | Dashboard widgets "respect the multi-level structure". | ⚖️ | B | S1 |
| DSH-02 | **Widgets count or sum across all levels.** You can't show "level-0 only" or "leaves only". A Numbers widget counts every item on the board. Workaround: filter on a Type/Level column. | ➖ (major for G8) | B | S9, S24, S25 |
| DSH-03 | Chart sums can double-count across levels (expected 12, shown 36). No other way for now. | ➖ | B | S25 |
| DSH-04 | Numbers widget vs Chart widget give different counts. Chart double-counting bug open (Dec 2026); the Numbers widget was fixed Sep 2026. | ➖ Internal | B | S26 |
| DSH-05 | Dashboard List View: subitem collapse/expand breaks when a filter is active (known bug). | ➖ Internal | B | S27 |
| DSH-06 | Workload double-counts effort when the assignee sits on both the parent and its subitems. | ➖ Internal | B | S28 |

## VIEW: views and item surfaces

| ID | Fact | Effect | Grade | Source |
|---|---|---|---|---|
| VIEW-01 | **Kanban isn't usable**: it shows only 2 levels and status can render blank. Listed as "not available". | ➖ | B | S9, S29 |
| VIEW-02 | **Forms not available** for MLS boards (per IC go-live list). | ➖ | D (IC go-live list only; not in official doc; re-verify) | S9 |
| VIEW-03 | Gantt mirrors the hierarchy. The Dependency column works at every level (dependencies need Pro/ENT). | ➕ (major) | B | S1 |
| VIEW-04 | Critical path on MLS subitems: product says it is supported. A field team saw loading issues at about 3,000 items. Strict vs flexible dependency modes behave differently. | ⚖️ | B / D | S15, S11 |
| VIEW-05 | The Connected Items widget (Item View) can't expand subitems from an MLS board. The flag fix didn't resolve it, so it went to a DoW. | ➖ Internal | B | S30 |
| VIEW-06 | My Work doesn't show MLS subitems (two clients, Jul 2026). | ➖ | D | S31 |
| VIEW-07 | Activity log works for MLS subitems (it doesn't for classic subitems). | ➕ | B | S32 |

## PRM: permissions

| ID | Fact | Effect | Grade | Source |
|---|---|---|---|---|
| PRM-01 | **No granular permissions per subitem level.** | ➖ | B | S1 |
| PRM-02 | The board-permissions dialog hides the Subitems section. View restrictions still apply through the top-level parent ("assigned items visible" = subitems of assigned parents; Enterprise). | ⚖️ | B (code) | S33 |
| PRM-03 | You can't restrict who connects items at a given level. | ➖ | D (IC go-live list only) | S9 |

## API: API, integrations, apps

| ID | Fact | Effect | Grade | Source |
|---|---|---|---|---|
| API-01 | `boards` excludes MLS boards by default before API 2026-04. Filter with `hierarchy_types: [multi_level]`. Live enum `BoardHierarchy` = classic, multi_level. | ⚖️ | A (schema) + B (API guide) | S2, S3 |
| API-02 | Every mutation uses the main board ID at every depth. `subitems` returns all descendants flattened, so you rebuild the tree with `parent_item`. | ⚖️ | B | S2 |
| API-03 | Rollup values return an **empty `column_values`** unless you pass `capabilities: [CALCULATED]`. Status rollup returns `BatteryValue`. Customers have called this a breaking change. | ➖ (for integrators) | B | S2, S34 |
| API-04 | `items_page` filters only parents by default. Use `hierarchy_scope_config: "allItems"`. | ⚖️ | B | S2 |
| API-05 | Dropdown/People rollup (UNIQUE_VALUES) only from API 2027-01. | ⚖️ | B | S2 |
| API-06 | Integrations and apps built for classic subitems (separate subitems board ID) may not see MLS boards. Example: MS Teams tab unclear. Test every integration. | ➖ | D | S35 |
| API-07 | `use_mls_template` was documented but missing from the public schema in Oct 2026. | ➖ Internal | D | S36 |

## AI: AI features

| ID | Fact | Effect | Grade | Source |
|---|---|---|---|---|
| AI-01 | **AI Autofill isn't supported** on MLS. | ➖ | B | S1 |
| AI-02 | Agents can read and work on all levels (access comes from the parent board). Gaps: item-level permissions (IVP/IEP) cause errors, and Dependency values come back summarised (no linked IDs) without raw GraphQL. | ⚖️ | B | S37 |
| AI-03 | Vibe apps support MLS boards (gradual release since Jul 2026). Referencing rollup columns has been reported as problematic. | ⚖️ | B / D | S38 |

## PRT: portfolio, templates, resource management

| ID | Fact | Effect | Grade | Source |
|---|---|---|---|---|
| PRT-01 | **Portfolio at Scale (>200 projects per portfolio) can't be enabled for accounts using MLS projects** until MLS support at PAS GA (internal target Feb 2027). | ➖ (major for big PMOs) | B | S39 |
| PRT-02 | Managed templates: publishing new items to MLS instances scrambles the order and turns level-3 subitems into top-level items. Confirmed bug (Nov 2026). | ➖ Internal | B | S40 |
| PRT-03 | One template per portfolio (reported, may have changed). | ➖ | D | S11 |
| PRT-04 | The Resource column is added to new projects from the MLS project template. | ⚖️ | B | S41 |

## IMP: import and export

| ID | Fact | Effect | Grade | Source |
|---|---|---|---|---|
| IMP-01 | Export includes the hierarchy. | ➕ | B | S1 |
| IMP-02 | Excel import: a "Subitems" column holds each row's exact direct-parent name, and item names must be unique. | ⚖️ | B | S1 |
| IMP-03 | Import failed above about 99 subitems per parent (beta-era community report). | ➖ | D | S42 |

## Classic-board comparison anchors (for traceability)
- Classic: 1 subitem level, separate subitem columns, "Show summary on parent item" (sum/avg/median/min/max), full automation coverage for subitems is itself partial, Kanban/forms on items, 10k–100k items per board. Grade B/A, from S20 and scaling-watch.
