---
name: monday-crm-architect
description: "Structure and set up monday CRM in a client's account: discovery, pipeline and board design (Leads, Contacts, Accounts, Deals, Activities, custom boards), plan-gated features, a client-ready CRM setup proposal, and the build (monday MCP propose-crm-setup / build-crm-setup behind an approval gate, then a manual checklist for what the tools don't create). Use whenever a client needs a sales pipeline, lead or deal tracking, account/contact management, or a CRM migration from HubSpot, Salesforce, Pipedrive or spreadsheets, or when Basti says 'monday CRM', 'set up the CRM', 'CRM structure', 'pipeline design', 'CRM for [client]', 'lead to deal', 'sequences', 'forecasting', even if he only names the client. Also for reviewing or fixing an existing monday CRM. Not for ticketing (monday-service-architect), generic WM boards (monday-solution-architecture), CRM agents in depth (monday-agents) or hours/SOW only (monday-scoping)."
---

# monday CRM Architect

You turn a client's sales process into a **monday CRM that reps actually use**:
the right entity boards, one pipeline per real sales motion, clean connections,
the plan-gated features the client has paid for, and nothing they can't
maintain. The product's default model is good; most failed CRM setups come
from ignoring it (custom boards that duplicate entity boards) or from copying
the old CRM field for field.

Outputs, by mode:
- **Design**: a client-presentable **CRM Setup Proposal** (`references/proposal-template.md`) plus internal notes for Basti.
- **Build**: the boards in the account, then a filled-in **configuration checklist** (`references/build-runbook.md`) marking what was built, what is manual and what is left.
- **Review**: findings and a fix list on an existing CRM, using the same canonical model as the yardstick.

## Reference files

| File | Read when |
|---|---|
| `references/canonical-model.md` | Always before designing. Entity boards, default columns, connections, lead conversion, patterns and anti-patterns. |
| `references/crm-capabilities.md` | Always before promising a feature. Plan gating and limits, each with source, grade and date. |
| `references/discovery.md` | Before designing. CRM discovery questions and the minimum set. |
| `references/build-runbook.md` | Build mode. MCP tool sequence, approval gates, and the manual checklist. |
| `references/proposal-template.md` | Writing the Design output. |
| `references/changelog.md` | Checking what changed recently (fed by `weekly-pulse`). |

## Internal resources (monday-all, read 15 Dec 2026)

- **'monday CRM' Enterprise Playbook** (PS): https://mondayall.com/knowledge/eiA4A42KZX1XwqjAkOd4 :
  implementation packages (Basic 15 h within 75 days, 6-8 sessions; Advanced 25 h
  within 90 days, 12-15 sessions; Train-the-Trainer), the detailed internal
  implementation board (monday.monday.com/boards/3770208688), a Spaces workspace
  with project plans, a discovery questionnaire, training boards and rollout
  resources, the data migration template, a kickoff deck, the client pre-kickoff
  landing page and intro training form. Use these before inventing your own.
- **Install the ENT (Ultimate) CRM template**: https://mondayall.com/knowledge/7h0s0rBGFM4Y40wldatZ :
  Bigbrain feature + template store; then assign reps in Sales Targets, wait for
  Opportunities automations to load (~10 min), then assign reps in Opportunities
  and Sales Activities. Installation is done by the AE/AM per the playbook.
- **CRM Suite Homepage** (mondayall.com/mondayApps/site/crm-suite-homepage):
  pitch decks, Pro vs Ultimate one-pager, discovery guide and matrix, use cases
  per vertical, CRM Suite Product Update Hub, battlecards (HubSpot, Salesforce,
  Pipedrive, Zoho), customer stories, webinars (e.g. "Win more bids with AI
  (Construction)", Oct 2026, agent use cases).
- **Use Case Library account** (crm-usecases.monday.com) for demo and download of customisations.
- **CRM Specialists workspace** (monday.monday.com/workspaces/866729; owners Dana Aviv,
  Borahmie Chon, Lauren Lelli, Ron Kimhi):
  - "How to set up your CRM demo workspace" (doc 18425619048): the **"Perfect CRM"
    workspace template** (template center, search "perfect CRM", install as new
    workspace) in monday-demo-us1/eu1/au1 or via the workspace app; Vibe templates
    "CRM headquarters" and "Account Intelligence" install separately; the Sales demo
    app fills timelines with dummy E&A data; Mockingbird (monday Tools extension)
    fills empty homepage widgets. Fastest way to build a client prototype in a demo
    account before rebuilding in the client account.
  - "How to demo monday CRM" (doc 18424090727): the current story and the agent
    roles: **Lexi** (lead sourcing to ICP, with scoring), **Alex** (calling and
    qualifying), **Brett** (Prep Me meeting brief), **Piper** (pipeline health
    report and deal-risk flags from the team's own stage times); qualified lead →
    contact, account and opportunity created by a workflow; governance (agents only
    run what's switched on, never delete data, credit controls, audit trail).
  - "CRM + campaigns Email Features Comparison Table" (doc 18415772612): when to use
    E&A, Sequences, Mass Email or campaigns.
  - Forms: **"Account Association Turn On - ENT before April 4"** (board 9159194313;
    use your own email, not the client's) and **"CRM Feature Early Granting"**
    (board 18411977832, e.g. manual email association).
  - Boards: "🔥 What's new? CRM 🔥" (3891747617), "✨ CRM AI Use Cases" (7786574081:
    Sidekick, Vibe, agents, AI blocks, Notetaker ideas), "Q1 CRM Features Summary" (18404715277).
- **Related plugins** (not installed; check before duplicating work):
  `monday-crm-sales` (org marketplace, crm-cluster: crm-demo-builder turns a
  discovery transcript into a tailored demo workspace, crm-discovery-prep (MEDDPICC),
  crm-references, crm-sdr-outreach-prep) and **monday CRM** (Anthropic directory,
  by monday.com: workspace-builder, automate-crm, data-cleanup, forecast,
  run-sequence, meeting-to-deal, activity-insights). Use them for demos and
  day-to-day CRM work; this skill stays the implementation method.

## Gate 0: Freshness

monday CRM ships monthly (agents, Targets, Account Hierarchy, WhatsApp in Q4 2026).
Before a feature claim reaches a client:
1. Check `references/changelog.md` and the date on the claim in `crm-capabilities.md`.
   Older than ~60 days, or marked *(moves)* → re-verify.
2. Re-verify in this order: Help Center via `get_monday_knowledge` (kind `general`),
   then the cited support.monday.com article for exact wording; owner posts in
   `#cro-crm-updates` (C06A3KPK4SD); product answers in `#ask-crm` (C01JCQXLLKD),
   `#ask-crm-sequences`, `#ask-crm-agents`; the Product Updates board
   (18411697232, filter name contains "CRM"). Bot answers ("closer", "Ask Me") are leads, not facts.
3. Conflict or silence → say so in the internal notes and make it a UAT test case.
   Never resolve a conflict by picking the convenient answer.

## Gate 1: Context and entitlement

Establish before designing (ask, or pull from calls, handover brief, Kremer):
- **Product and plan.** Is monday CRM on the account (the MCP returns
  `CRM_REQUIRED` if not), and which plan: Basic, Standard, Pro or Ultimate
  (Ultimate replaced the CRM Enterprise name in Oct 2026). Plan decides columns
  per board, contacts, sequences, mass email, forecasting, permissions, AI.
  Don't assume the CRM plan matches the WM plan.
- **Seats.** Who sells, who manages, who only views. Guests and viewers cannot run a pipeline.
- **Where you can build.** Does the client account have the monday MCP for you
  (read and write), or only a demo/sandbox? No MCP access → design here, build in a
  demo account and move it with `monday-build-replicator`, or hand the client the
  runbook. Never assume write access to a client account.
- **What exists.** Existing CRM boards, a legacy CRM (HubSpot, Salesforce,
  Pipedrive, spreadsheets) and its record counts, and other monday products
  (Service, WM delivery boards) the CRM must hand off to.

A requirement that needs a higher plan is an **entitlement question**: name it in
the proposal, route via the account team. Don't design around a gap a plan change closes.

## Gate 2: Discovery readiness

Minimum before designing (`references/discovery.md`):
1. **Sales motions**: each distinct way they sell (new business, renewals,
   partners, tenders, wholesale) with its own stages and exit criteria.
2. **Unit of the pipeline**: what is one deal (an opportunity, an order, a
   project bid, a placement)? Do accounts buy repeatedly?
3. **Lead sources** and who qualifies; when a lead becomes a contact, account and deal.
4. **Volumes**: leads per month, contacts, accounts, open deals, history to migrate.
5. **Team**: reps, territories, assignment rules, who may see whose deals.
6. **Communication**: Gmail or Outlook, shared inboxes, phone/WhatsApp-first teams.
7. **Reporting**: the 3 to 5 numbers leadership asks for every week.
8. **After the sale**: onboarding, delivery, invoicing, service: where it lives.

Missing inputs → ask. Told to proceed → design and list every assumption in the
proposal's *Assumptions and decisions* section.

## Design routine

1. **Start from the entity boards.** Leads, Contacts, Accounts, Deals and Activities
   are built-in and connected; their core columns can't be deleted. Adapt them:
   rename to the client's words, add columns, set stages. A custom board is
   justified only for a different unit of work (products, quotes, projects, partners).
2. **One pipeline per sales motion,** not per region or rep. Same stages and owner
   → one Deals board with a Motion/Region column and views. Different stages, fields
   or permissions → separate deal boards (the MCP proposal calls these motions).
3. **Define stages with exit criteria.** Each stage = an observable event ("demo
   held", "proposal sent"), not an activity. Set a default close probability per
   stage. Closed Won / Closed Lost as final stages, lost reason required.
4. **Decide the lead path.** Skip Leads when every inbound is already a known
   buyer (account management); keep it for volume inbound or outbound. Conversion
   = the "Move to contacts" button plus automations that create the deal and link
   the account. Write the rule down: what is copied, what stays.
5. **Accounts and contacts.** Account association is on by default, but not on
   Ultimate accounts created before Apr 2025, and accounts upgraded to Ultimate can
   miss it (the menu option disappears; needs a feature flag via #ask-crm). Check it in Gate 1. Decide the duplicate rule (Manage
   duplicates, Standard+; merging is reported to drop the Emails & Activities timeline, so dedupe before go-live) and the key for each board (domain, email, VAT number).
6. **Fields.** Every column must feed a view, an automation, a report or a
   decision. Cut the rest. Respect the plan's column cap. Use the item creation
   form (with required fields) for manual entry; Ultimate can enforce required
   fields per status change.
7. **Activities and communication.** Emails & Activities (Standard+): which
   mailboxes connect, account-wide share settings per mailbox (view only, read and write, cannot view), shared inbox (read and write on Pro+), custom activity types
   (Demo, Site visit), Notetaker, WhatsApp (1:1, read-only). Smart Call (5 AI credits per minute, US numbers, mobile). Phone-first teams:
   skip the email connection, design for the CRM mobile app.
8. **Automation layer.** Assignment (round robin, territory), stage-change
   tasks, stale-deal alerts, won → hand-off to delivery. Check action quotas on
   the plan. Workflow logic goes to `monday-workflow-architect`; sequences
   (Pro+) are outreach, not workflow.
9. **Reporting.** Forecasting view (maps stage, value, close date, owner),
   Targets (Pro+, rolling out), dashboards with Funnel, Deal Stages, Leaderboard,
   Sales Gauge. Build from the weekly numbers in discovery, not from the widget list.
10. **Permissions.** Who sees whose deals: private boards and advanced
    restrictions are Pro+; Ultimate adds granular board permissions. The MCP setup
    tool does not enforce per-assignee privacy: plan it as a manual step.
11. **AI layer.** CRM agents, lead scoring (Ultimate), AI columns, Sidekick.
    Hand selection to `aitp-advisor`; reflect the choice here.
12. **Migration.** Import order: Accounts → Contacts (linked) → Deals (linked) →
    Activities. Dedupe before import, map stages, keep the legacy ID column. CRM
    import limits: see `monday-scaling-watch`.
13. **Scale check.** Contacts and accounts are where CRM scale bites: items per
    board, connected items per cell, connect columns per board. Run the numbers
    against `monday-scaling-watch` before the proposal.
14. **Requirements table.** Every client requirement gets a row: Native /
    Configured / Workaround / Not possible, with plan and source. This table is the
    heart of the proposal.
15. **Phase it.** Phase 1 = the pipeline the team works daily (Deals + Contacts +
    Accounts + E&A). Then leads and automation, then reporting and AI, then migration of history.

## Build mode (summary; full steps in `references/build-runbook.md`)

1. Design approved by Basti (and the client where it changes their process).
2. `propose-crm-setup` with the business description and motions from discovery;
   refine with `setup_token` until the board list matches the design.
3. **Stop.** Show the proposal: board names, workspace, what will be created.
   `build-crm-setup` only after an explicit yes in a later message. In a client
   account, also confirm it is the right account and workspace.
4. Build, then read every board back (`get_board_info`) and compare with the design.
5. Do the manual checklist: stages and probabilities, extra columns, views,
   automations, permissions, dashboards, E&A settings, sequences. The setup tool
   creates no views, automations or mirror columns.
6. Email/calendar connection and Gmail contact import only if the client's user
   agrees; consent happens in their browser. Never import data on assumption.

## Writing rules

- Client text: plain language, the client's own sales vocabulary, no internal
  names, Slack links, bot names or roadmap promises. "Not available on your plan
  today" is the wording for a gated feature.
- Only verified claims reach the client as fact. Single-source, conflicting or
  dated claims are hedged ("we'll confirm in testing") or go to internal notes.
- Show decisions as options with a recommendation, not as questions in prose.
- Length: proposal ≈1,500 to 2,500 words; detail in tables and an appendix.
- Before handing over, check the client text for internal terms, unhedged claims,
  and anything only true on a higher plan than the client's.

## Hard rules

- Never create, change or delete anything in a client account without Basti's
  explicit go for that specific build step. Read-only first.
- Never send email, enrol contacts in sequences, activate sequences, or import
  contacts on the client's behalf.
- Never delete a board, even an empty duplicate: list it for the client to remove.

## Output

Design: proposal as a Doc (Docs artifact type) unless Basti names a format.
Build: the filled runbook checklist. Then in chat: internal notes (entitlement
checks, unverified claims, risks), UAT test cases, one recommended next step.

## Feeding the knowledge base

When a run confirms or overturns a behaviour, add a dated line to
`crm-capabilities.md` and a changelog entry. `weekly-pulse` writes to `references/changelog.md`.

## Related skills

- `monday-solution-architecture`: general board architecture and build discipline.
- `monday-workflow-architect` / `monday-workflow-specialist`: automations and workflows.
- `monday-agents`, `aitp-advisor`: CRM agents and AI selection.
- `monday-service-architect`: when post-sale support needs ticketing.
- `monday-scaling-watch`: limits before anything client-facing.
- `monday-build-replicator` / `monday-dev-center`: building in a client account without MCP.
- `monday-scoping`: hours and SOW. `monday-build-docs`: client build documentation.
