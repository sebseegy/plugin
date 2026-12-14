# monday Service — capability catalogue

**Snapshot: 2026-12-14.** Each line carries a source code and confidence.
Sources: **HC** = support.monday.com article (named), **PM** = Service product
team answer in #ask-monday-service, **SC** = ServiCue bot (lead, not fact),
**AB** = AI Brain CS Knowledge. Confidence: (high) documented or PM-confirmed;
(medium) single secondary source; *(moves)* = likely to change, re-verify.

## Plans at a glance (HC "Available plan types on monday service")

| | Standard | Pro | Enterprise |
|---|---|---|---|
| Tickets | unlimited | unlimited | unlimited |
| AI triage (categorise/prioritise) boards | 1 | 3 | unlimited |
| Customer Portal users | 10 | 100 | unlimited, multiple portals |
| Automation actions / month | 250 | 25,000 | 250,000 |
| Integration actions / month | 250 | 25,000 | 250,000 |
| Dashboard board sources | 5 | 20 | 50 |
| Incident management | – | ✓ | ✓ |
| Workflow builder, Email Automation, templates & signatures | – | ✓ | ✓ |
| Outlook shared mailbox channel | – | – | ✓ |
| Mandatory fields for resolution (conditional status) | – | – | ✓ |
| Teams integration, portal from board, account pre-fill | – | – | ✓ |

Licensing: agents are Service seats. Requesters/participants by email or portal
are not seats. Viewers free; guests: 3 free then billed. (HC plans, high)

## Channels (HC "Connect channels using monday service", retrieved 2026-12)

- Channel types: Gmail, Outlook, Outlook **M365 shared mailbox** (Enterprise),
  monday **Service Inbox** (custom address before @; domain not customisable
  yet), **Ticket form**. Teams (Enterprise). (high)
- Each incoming email/form submission → new item in *Unassigned tickets*.
  Item name = subject; description = body; customer = sender. (high)
- Auto-replies with Auto-Submitted header are filtered out. (high)
- Agents reply from the channel address the ticket came in on. (high)
- One email address → one Tickets board (connecting elsewhere disconnects). (high)
- Multiple channels per board allowed; **Channel column** auto-fills which
  inbox a ticket came from → route with a workflow. (SC confirmed by product, high)
- Shared mailbox requirements: true M365 shared mailbox (not group/DL),
  M365 Business licence or higher, signing account has access, admin
  approval may be needed, on-prem not supported. One mailbox per monday
  user per Outlook login. (high)
- Attachments from composer: 15 MB. Service Inbox inbound email size 30 MB. (high / AB medium)
- Password reset on the connected account disconnects the channel. (high)
- Connect via the Service **Channels** button only — connecting via
  Emails & Activities breaks Service logic. (AB, medium-high)

## Threading (PM, Oct–Nov 2026)

- Matching is by email conversation headers — Outlook conversationId, with
  In-Reply-To/References fallback. **Subject is not used**; AW:/RE:/FW:
  prefixes don't matter. (PM Yuval Batash 14 Oct 2026, high)
- Replies stay on the ticket even if the monitored mailbox is removed from the
  thread later, as long as the reply still reaches the channel. (PM 19 Nov, high)
- Forwards stay on the ticket only if the mail client keeps them in the same
  conversation; a fresh forward/new email creates a new ticket. (PM, high)
- Email sent *from* the connected mailbox in Outlook is outgoing → never
  creates a ticket. To start a conversation, create the ticket in monday and
  send from the ticket. (PM 12 Oct, high)

## Ticket board (HC "Managing tickets with monday service", 2026-12-11)

- Groups: Unassigned → Open → Waiting for response → Resolved; items move by
  status. Default view "My & Unassigned" hides Resolved. (high)
- Core columns: Description, Agent (People), Customer name, Status, Request
  type, Priority, Resolution date (auto), Participants (requester + CC),
  SLA, Attached files, Email (core — pre-built automations need it),
  Creation date. (high)
- "New Reply" status set automatically on inbound reply. Two triggers:
  *any* reply on the thread vs *requester-only* reply. (PM 23 Sep, high)
- Participants: ≤1,000 addresses per column, 20,000 per board. (high)
- Merge: same board only; primary keeps its fields; participants added;
  messages **not** copied (merge event links them); **irreversible**. (high)
- Composer pre-fills To/CC from thread + Participants; CC/BCC and
  attachments supported. (high)
- **Send new email** from a ticket to any address → new thread logged on the
  ticket; replies log back to the ticket. (PM, high; one unreproduced field
  report Oct 2026)
- Timeline: newest first, order not reversible; composer minimised/full only;
  @mentions only in internal activities/updates. (PM 30 Nov, high)

## SLA (HC "SLA column on monday service", 2026-12-14)

- One SLA column per policy; multiple per board. (high)
- Target per label of a chosen status column (priority, type, sentiment) +
  "Anything else" fallback; recalculates if the label changes. (high)
- Start: item created, or status = X. Stop: chosen statuses / all done.
  Pause: chosen statuses. → **First-response SLA** = separate column
  (start on create/assigned, stop on a "responded" status). (high)
- Modes: **Work hours** (account default schedule only — custom schedules
  ignored; timezone chosen) or **24/7** (nights, weekends, holidays count). (high)
- About-to-breach lead time (min/h); "Set workflow" creates a *When SLA is
  about to breach* workflow — add the action (notify, escalate). Set lead time
  0 to act at breach. (high)
- Auto-created *Total time passed* column for dashboards. (high)
- Pause/Resume SLA workflow blocks (Pro+). (high)

## Routing and assignment (HC "Smart assignment on monday service")

- Round robin on the Agent column (team-based, resets every 30 days). (high)
- AI auto-assign: input column + agents with skills/roles. (high)
- Rule-based: workflow on Channel/category → assign. (high)

## Automation and workflow blocks (Pro+)

- Email Automation recipes: on create / status change / date / specific
  status → message to sender, dynamic fields. (high)
- Workflow blocks: Auto reply, Send new email, Round robin, Pause/Resume SLA,
  *When timeline item is created* (email, call summary, meeting, note, portal
  message, form submission), Wait for Teams button click. Email loops possible
  with Send email; put {{Activity content}} first. (high)
- Cross-board **match** recipes: on create / on column change → connect the
  item where column matches column on another board (one target board per
  recipe). (HC "Cross board automations", high)
- AI Workflows: **Find matching item** (any board, by column value), Find
  connected item, Move item to board. (HC "AI Workflows features", high)

## AI

- AI columns on Tickets board: summarise, categorise, sentiment, extract,
  assign. **Unlimited AI credits on Tickets, CSAT survey, Incidents boards**;
  AI blocks in workflows still consume credits. *(moves)* (HC, high) — a
  #ask-monday-service answer on 14 Dec 2026 calls this "for a limited time":
  don't promise it as permanent.
- Sidekick: board-level workload/urgency; ticket-level summary, next steps,
  **draft replies**, similar resolved tickets, **duplicate/merge suggestions**
  (open tickets, last 30 days, same requester, same board, similar title AND
  description). Admin-controlled. (HC, high)
- **Service AI** (agents + Supervisor), beta, not charged in beta *(moves)*:
  Supervisor routes by agent Mission & Scope; agent needs scope + knowledge
  to activate; low knowledge coverage → human; agents don't hand off to other
  agents; Info Collection up to 5 fields written to ticket columns (rolled out
  Oct 2026); channels: portal chat, email, forms, Teams. (HC "Get started with
  monday service AI agents" + PM/SC, high/medium)
- Knowledge Assistant (learns from past tickets, drafts KB articles for
  approval): alpha/beta, ticket boards only as source. *(moves)* (PM, medium)
- No native bridge Service AI agent → platform agent; pattern is ticket-board
  automation on AI status ("Routed to human") triggering a platform agent. (SC, medium)

## Portal

- Customer Portal: external URL, visitors needn't be monday users; links,
  forms, articles by category; **My Tickets** for requesters (Participants can
  view/reply). (HC, high)
- Portal v2 with Service AI chat: only for accounts that adopted Service AI
  after July 2026. (HC, high) *(moves)*
- Portal-chat after human handoff: automated final reply goes out by email,
  not back into chat. (SC, medium)

## Incidents

- Incidents board (Pro+) links many tickets to one incident. (HC, high)
