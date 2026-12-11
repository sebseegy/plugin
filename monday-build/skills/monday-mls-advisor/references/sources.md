# Sources (snapshot 2026-12-11)

All Slack sources are **internal**. Never cite them, or name the accounts in them, in client material.

## Official (grade B; S3 live schema = grade A)
- **S1**: support.monday.com, *Multiple levels of subitems on monday.com*. Last modified 2026-12-10. https://support.monday.com/hc/en-us/articles/29810815287570-Multiple-levels-of-subitems-on-monday-com
- **S2**: developer.monday.com, *Working with multi-level boards* (API guide; copy retrieved 2026-12-09; partly older than S1 on availability). https://developer.monday.com/api-reference/docs/multi-level-boards-api-guide and https://developer.monday.com/api-reference/docs/working-with-multi-level-boards
- **S3**: live GraphQL schema check via monday MCP, 2026-12-11. `BoardHierarchy` = {classic, multi_level}. `CalculatedFunction` = {MIN, MAX, SUM, MIN_MAX, UNIQUE_VALUES, NONE, COUNT_KEYS}. `StatusCalculatedFunction` = {COUNT_KEYS}. Query `would_create_mls_rollup_cycle` exists.
- Classic subitems overview: https://support.monday.com/hc/en-us/articles/360011905480-The-Subitems

## Slack, monday internal (grade B if staff/product owner confirmed, else D)
- **S9**: #emea-ic-silly-questions. An IC's go-live list of accepted MLS limitations (rollup of mirror/formula, group by rollup, connection permissions, widgets show all levels, Kanban/Forms/Required columns not available). Same thread: 5,000 cap, strict vs flexible dependencies, one template per portfolio. https://monday.slack.com/archives/C097ST8KN2E/p1788256206230499
- **S10**: #global-professional-services-team. VOC/EWM ranked MLS gap list (Jul 2026): needs AVERAGE rollup, parent/sub automation duplication, the 5,000 limit. https://monday.slack.com/archives/C08KP5B3FE3/p1783347957697189
- **S11**: same thread as S9 (field replies).
- **S12**: #ask-boards. Can't move a subitem to another group; convert-to-parent workaround. https://monday.slack.com/archives/C01141M8AAC/p1793986297963199
- **S13**: #ask-boards. No expand-all or saved expanded state; product "considering". https://monday.slack.com/archives/C01141M8AAC/p1795471787098029
- **S14**: #ask-boards. Batch Timeline change fails on level 3. https://monday.slack.com/archives/C01141M8AAC/p1793884647141259
- **S15**: #ask-projects. Critical path on MLS supported per product; loading issue at ~3k items. https://monday.slack.com/archives/C02QVTZS5N0/p1792308077861839
- **S16**: #ask-projects. MLS project vs MLS board, same performance (bot answer). https://monday.slack.com/archives/C02QVTZS5N0/p1791305586674409
- **S17**: Formula over rollup in alpha. #ask-monday-db (Ori Barak, 2026-09-15); #data (Aran Webster, 2026-09-02); #ic-questions https://monday.slack.com/archives/C03T1CJNY6L/p1789648336698319 ; baseline/snapshot difference column unsupported, #ask-projects (2026-09-15).
- **S18**: Date maths on MLS. #ic-questions https://monday.slack.com/archives/C03T1CJNY6L/p1785920528083549 ; churn-risk escalation, #ask-boards (2026-09-14).
- **S19**: #ask-boards. Progress Tracking ignores rollup Status (code-confirmed, no planned fix). https://monday.slack.com/archives/C01141M8AAC/p1793312514063669
- **S21**: #ask-ai-workflows. Item vs subitem blocks, Find matching subitem, create-under-sub flag, loop bug. https://monday.slack.com/archives/C050HR7DV46/p1793898422601199
- **S22**: #ask-ai-workflows. Nested creation + timeline cascade only partly confirmed. https://monday.slack.com/archives/C050HR7DV46/p1791537698291319
- **S23**: #ask-ai-workflows. Workflows can't target a subitem tier; product request logged. https://monday.slack.com/archives/C050HR7DV46/p1790281610310569
- **S24**: #multi-level-subs-data (2026-06-29). Numbers widget counts all levels.
- **S25**: #ask-boards. Chart sums across levels, "no other way for now": https://monday.slack.com/archives/C01141M8AAC/p1778072772747889 ; Numbers vs Chart mismatch: https://monday.slack.com/archives/C01141M8AAC/p1792504552215819
- **S26**: #analytics-core-dow (2026-12-08). DOW 13700770224, chart over-count on MLS.
- **S27**: #ask-dashboards-widgets (2026-12-08). List View collapse/expand bug with filters.
- **S28**: #rm-alerts (2026-09-21). Workload double-count on MLS.
- **S29**: #multi-levels-of-hierarchy (2026-01-07) and the beta channel (2026-02-22). Kanban shows 2 levels, blank status.
- **S30**: #ask-boards. Connected Items widget can't expand MLS subitems. https://monday.slack.com/archives/C01141M8AAC/p1788464224507809
- **S31**: #ask-solution-engineering (2026-07-24) and #cxuplift-officehours (2026-06-30). MLS subitems missing from My Work.
- **S32**: #clue-and-business-events (2026-12-09). Activity log works for MLS subitems.
- **S33**: #ask-boards. Permissions dialog hides Subitems on MLS; restriction applied via top parent. https://monday.slack.com/archives/C01141M8AAC/p1796099896716559
- **S34**: #ask-platform-api / #ask-apps-framework (2026-09-04, 2026-12-09). `capabilities: [CALCULATED]` required.
- **S35**: #ask-people-and-interactions (2026-12-07). MS Teams tab + MLS unclear.
- **S36**: #ask-boards (2026-10-15). `use_mls_template` not in public schema.
- **S37**: #ask-ai-agents. Agents on MLS, IVP/IEP and dependency-read gaps. https://monday.slack.com/archives/C0A8K7NDS8L/p1789903934292719
- **S38**: #ask-vibe-ai (2026-07-09 release; 2026-02-26, 2026-06-02 rollup references).
- **S39**: Portfolio at Scale blocked for MLS until GA. https://monday.slack.com/archives/C02QVTZS5N0/p1796932512492029 ; #ask-ent-reporting enablement triage (2026-12-03, 2026-12-07: "MLS supported by GA (February)").
- **S40**: #ask-managed-templates. MLS managed-template publish scrambles levels (bug). https://monday.slack.com/archives/C05RVDPR27P/p1795633373065429
- **S41**: #ask-resource-management (2026-07-21). Resource column on MLS project template.
- **S43**: #acct-officeworks-au (2026-09-24). Retail build hit the 5k cap; Vibe overlay proposed.

## Community and marketplace (grade D unless noted)
- **S20**: Classic "Show summary on parent item" functions (sum/average/median/min/max). https://community.monday.com/t/sum-of-values-from-a-column-in-subitems/65287 · https://community.monday.com/t/averaging-numbers-in-multiple-subitems/96121
- **S42**: Excel import into MLS failing above ~99 subitems per parent (beta). https://community.monday.com/t/excel-imports-into-sub-item-board/123407
- **S44**: Adaptavist *Unlimited Subitems* (third-party app; data handling and security must be checked). https://docs.adaptavist.com/us/latest
- **S45**: *Rollup Subitems* marketplace app (rolls subitem values into real Number columns). https://monday.com/marketplace/10000124

## Not checked (gaps)
- Mobile app behaviour on MLS: no source found.
- Official statement on Forms + MLS: none in S1; only field-grade (S9).
- Guru/Workplace knowledge-base articles: not reached in this pass.
