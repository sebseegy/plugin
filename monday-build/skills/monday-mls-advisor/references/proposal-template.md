# Client-facing proposal template: multi-level subitems recommendation

Rules: grade A/B facts only, no Slack, bug or roadmap references, no other client
names, date-stamp limitations ("as of <month year>"). Draft only. Basti reviews
before anything is sent.

---

# <Client>: Work breakdown structure in monday.com
*Recommendation, <date>*

## 1. What you told us you need
| # | Need | Priority |
|---|---|---|
| G# | <client words> | Must / Should / Could |

## 2. Our recommendation
**<Verdict in one sentence>**, e.g. "Use a classic project template with connected task boards, plus one multi-level project for the engineering programme."

Why, in three bullets tied to the needs above.

## 3. How each option meets your needs
| Need | Multi-level subitems | Recommended setup | Notes |
|---|---|---|---|
| … | ✅ / 🟡 / ❌ | ✅ / 🟡 / ❌ | one line |

## 4. What multi-level subitems do well
(Pick only what matters for this client.)
- Up to five levels of work on one board, with the hierarchy on the Gantt chart.
- Dependencies between tasks at any level.
- Automatic rollup of status, dates, timelines and totals to every parent; parents complete when all children are done.
- Search and filters keep the full parent path in view.
- Export keeps the hierarchy.

## 5. Current platform constraints to be aware of (as of <month year>)
(Pick only what matters for this client; grade A/B only.)
- Capacity: up to 5,000 items per multi-level board (all levels) and 750 under any single top-level item. Classic boards allow far more.
- Existing boards can't be converted. Work moves over with "Move to board", and unmapped columns are not carried.
- Every level shares the same columns.
- Rolled-up values can trigger automations but can't be used as automation conditions or actions, or inside formula and mirror columns. Rollups support sum/min/max (not average).
- Automations are set up separately for top-level items and for subitem levels.
- Dashboard widgets count every level together. We add a "Level" column so reports can separate them.
- Kanban view and required fields are not available for sub-levels; permissions can't be set per level; AI Autofill isn't supported.
<!-- Forms on sub-levels: only an IC field report (grade D, VIEW-02). Test on the account; don't state it to the client until a B source exists. -->

## 6. Recommended setup
Boards, levels and connections (short diagram or table), rollup approach, automations, dashboards.

## 7. Risks and how we manage them
| Risk | Mitigation |
|---|---|

## 8. Decisions we need from you
- Confirm the must-haves in section 1.
- Accept the constraints in section 5 (if multi-level is chosen).
- <other>

*We validate these platform behaviours again before go-live, as monday.com updates this capability regularly.*
