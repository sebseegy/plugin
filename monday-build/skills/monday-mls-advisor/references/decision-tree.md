# MLS decision tree

## 1. Goal inventory (fill per client: must-have / nice / not needed)

| # | Goal | Probe question |
|---|---|---|
| G1 | Deep WBS | "How many levels have their **own owner, date and status**?" (Levels without these are checklist detail, not hierarchy.) |
| G2 | Rollups | "Which numbers or dates must add up to the parent? Sum, min/max, or **average/weighted**?" |
| G3 | Dependencies / critical path | "Do dependencies exist between sub-tasks, and does anyone manage by critical path?" |
| G4 | One view of the tree | "Who needs to *see* the full tree, and who edits it?" |
| G5 | Distinct entity types | "Is each level the same kind of thing (a task) or different things (fund, investment, task)? Do levels need different columns?" |
| G6 | Templated creation | "Are projects created from templates? Automatically on approval? How many templates?" |
| G7 | Automation depth | "List the automations you expect at each level." |
| G8 | Level-specific reporting | "Do dashboards need counts or sums per level (e.g. number of deliverables vs number of tasks)?" |
| G9 | Level-specific permissions | "Should anyone see or edit only some levels?" |
| G10 | Scale | "Items per project today and in 12 months? Largest single parent? Concurrent projects? Projects per portfolio?" |
| also | Views | "Kanban? Forms that create sub-level work? Required fields? My Work for assignees?" |
| also | Existing boards | "Are we migrating live boards with history?" |
| also | Integrations and AI | "Which apps, integrations or AI features touch this board?" |

## 2. Hard disqualifiers. Any one means *don't recommend MLS* unless the client signs off the gap
1. Expected items per board (all levels) **> ~4,000 within 12 months**, or any parent > ~600 descendants. The caps are 5,000 and 750 (SCL-01/02). Keep 20% headroom.
2. **Must convert existing boards** while keeping history, updates and automations (STR-03).
3. **Level-specific permissions** are a must-have (PRM-01).
4. **Kanban or Forms** at sub-levels are must-haves (VIEW-01/02).
5. **Automated templated creation of the multi-level tree** is core to the process (AUT-06, PRT-02).
6. **Formulas or mirrors over rollups** are must-haves (e.g. % complete average, date maths across levels) and the account isn't in the formula-rollup alpha (CAL-03/04/05).
7. Portfolio needs **>200 projects now** and those projects would be MLS (PRT-01, internal until PAS GA).
8. Levels are **different entity types** needing different columns (STR-04). This is a design smell; use P2.
9. **AI Autofill** on the tasks is in scope (AI-01).

## 3. Fit signals (+) vs friction signals (−)
Score +2/+1 and −1/−2, then sum.

| Signal | Weight |
|---|---|
| Single complex plan (engineering, pharma/clinical, construction, regulatory) needing ≥4 levels with owner/date/status | +2 |
| Gantt-centric planning with dependencies at sub-task level | +2 |
| Rollup needs are status / dates / timeline / sum / min / max only | +1 |
| Mostly manual updates; light automation | +1 |
| Enterprise plan, projects module in use | +1 |
| Needs export with hierarchy (e.g. to MS Project/Excel) | +1 |
| Heavy automation at sub-levels (notifications, assignment, status cascades) | −2 |
| Exec dashboards need per-level counts and sums | −1 |
| Average / weighted / formula-derived rollups needed | −2 |
| Integrations or apps read or write the board via API | −1 (each needs MLS testing: API-03/06) |
| Assignees live in My Work / Kanban | −1 |
| Board will be a managed template published to many instances | −2 |
| Growth trend that could reach 5k | −2 |

**Verdict:** a disqualifier → **Not recommended** (offer the mapped alternative).
Score ≥ +3 → **Recommended**. Score 0 to +2 → **Recommended with conditions** (list the accepted gaps and the mitigations). Score < 0 → **Not recommended**.

## 4. Conditions to attach to a "with conditions" verdict
- Item-count monitoring: dashboard Numbers widget on the board, with an alert at 4,000.
- A "Level/Type" column on every row for filtering widgets and views (DSH-02).
- An automation inventory per level, built and tested on a sandbox MLS board first (AUT-02/03).
- Integration smoke-test per app (API-03/06).
- Gaps accepted in writing; re-validate them at go-live, since the platform is moving.
- An exit path: P2/P3 structure documented in case the cap or a gap bites.

## 5. Common mis-framings (catch these early)
- **"Level 1 is the project."** → It's a portfolio/project board (P3), not an MLS level.
- **"Level 5 is the checklist."** → Checklist or doc (P6).
- **"We need to see it as a tree."** → A viewing need; consider P5 over storage in MLS.
- **"Our old tool (MS Project / Smartsheet / Asana) had it."** → Ask which reports and automations actually depended on depth. Smartsheet-style indent hierarchies often map to P4 + P5.
