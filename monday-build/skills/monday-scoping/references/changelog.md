# monday-scoping — confirmed release changelog

Dated log of changes relevant to scoping and effort estimation, newest entry
first, fed automatically by `weekly-pulse` each time it runs. Covers pricing
and packaging changes, new add-ons or credit models, changes to import limits
or row caps that affect data-migration effort, new product tiers or bundling,
and anything that changes how an engagement should be sized or priced.

## 2026-12-11 to 2026-12-15

- **Project product blocked on Pro — Release Board: fully released (B)** — Card tier reads "Pro +". Whether existing Pro accounts are affected is still open; read the spec before telling a Pro client.
  Source: https://monday.monday.com/boards/18432545655/pulses/13556991975

## 2026-12-01 to 2026-12-11

Enablement (B) where noted; digests (C, unverified) otherwise.

- **Pro: 150 private boards + Enterprise upgrade offer (B, scope conflict)** — About 6K Pro touch accounts were emailed 1 Dec: a 150 private board limit at their 2027 renewal and an early Enterprise offer; other Pro accounts unaffected for now. A board digest instead says it applies to new customers and adds a merged 25K automation+integration quota (was 50K counted separately). Confirm which applies before sizing a Pro client's automation volume.
  Source: #cco-enablement-updates 2 Dec 2026 ; board https://monday.monday.com/boards/18411697232/pulses/13693996574
- **Project product blocked on Pro (C, conflict)** — 8 Dec digest says fully blocked for Pro; the Nov entry below said new Pro accounts only. Check the account.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13739464828
- **Enterprise Organisation Hub v1 (C)** — Centralised IT admin hub, Enterprise only, fully released 9 Dec.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13759247159
- **Vibe add-on bought with AI credits (D, unverified)** — 10 apps = 10,000 credits/month; self-serve failed for a 45-seat Pro account. Don't scope on Pro until confirmed.
  Source: #ask-vibe-ai 7 Dec 2026

## 2026-11-16 to 2026-11-30

Board digest and Vibe FAQ (grade C/D, unverified).

- **Projects removed from new Pro accounts** — New Pro accounts can't create project boards; existing Pro accounts unaffected. Raise the Enterprise conversation early when a new Pro client needs projects.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13610871236
- **Vibe sizing numbers** — Average app ~2,000 build credits; Opus ~200–600 per prompt; runtime AI ~4 credits per call; integrations and API calls 1 credit; board reads/writes and file exports free. Publishing needs a paid bucket (10 apps $100/mo, 25 apps $250/mo; Enterprise 50+ seats start at 25). More than 5 boards per app, public apps or viewer access all need Growth.
  Source: Vibe FAQ doc https://monday.monday.com/docs/18397954182 (pasted by Basti 2026-11-24)

## 2026-10-12 to 2026-10-19

- **Credit-bearing usage** — Vibe external API calls: 1 credit each; agent run cost shows per run in the Activity view, with My Agents under-counting vs Admin (fix in progress). Factor into credit/budget scoping.
  Source: Slack #ask-vibe-ai, #ask-ai-agents (2026-10-15/19); board (https://monday.monday.com/boards/18411697232/pulses/13285463155)
- **Phone channel** — Agent Phone beta is Israel and US only; exclude from EMEA scope for now.
  Source: Slack #ai-agents-product-updates (2026-10-15)
