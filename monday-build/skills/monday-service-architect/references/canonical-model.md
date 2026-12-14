# monday Service — reference architecture and patterns

## Reference architecture

| Board | Archetype | Unit | Notes |
|---|---|---|---|
| **Tickets** (one per team/SLA regime) | PROCESS | one requester conversation / case | Channels feed it. Status lifecycle drives groups. SLA columns live here. |
| **Incidents** (optional, Pro+) | PROCESS | one root-cause event | Links many tickets. |
| **Customers / Accounts** | REPOSITORY | requester organisation | Use the CRM Accounts board if CRM is on the account; don't duplicate. |
| **Contacts** | REPOSITORY | person | Email columns here feed composer auto-suggest (same workspace). |
| **Assets / Products / Sites / Plots** | REPOSITORY | the thing the ticket is about | Usually exists already in WM. Link, don't copy. |
| **Downstream work** (remedials, visits, change requests, Dev bugs) | PROCESS / PROJECT | work order | Created from a ticket, connected back, status mirrored. |
| **Knowledge base** | REPOSITORY / docs / portal articles | article | Feeds Sidekick, Service AI agents, portal. |
| **CSAT** | auto | survey response | Unlimited AI credits apply. |
| **Service dashboard** | — | — | Respect dashboard board-source limits per plan. |

Status lifecycle (default, extend don't rename): New / Unassigned → Open →
Awaiting customer (pauses SLA) → New reply → Resolved / Closed.

## Recurring patterns

### P1 — Multiple inboxes
- Same team, same SLA → one Tickets board, several channels, **Channel
  column** + workflow for routing.
- Different team, SLA or confidentiality → separate Tickets boards (one email
  address can only feed one board anyway). Item-level permissions if one board
  must hold restricted tickets.

### P2 — System notification consolidation (portals, alerting tools, reminders)
Problem: external systems send a *new* email per event (new case, update,
appointment reminder, thank-you). Header threading won't group them → one
ticket per notification. Sidekick duplicate detection only partly helps
(same sender, similar title AND description, 30 days).

Design:
1. AI columns on intake: **Message type** (New case / Update / Reminder /
   Multi-case reminder / No action) and extracted keys (external case ref,
   asset/plot id, address).
2. Workflow on create: if Message type ≠ New case → **Find matching item**
   (open ticket where External ref = extracted ref, else asset key) →
   write a note/update on the master ticket (with the message summary and a
   link) and set its status to *New update* → mark the notification ticket
   *Logged to [case]*, connect it, and resolve/archive it.
3. Multi-case reminders and No action: never create a case; label and
   auto-resolve, or park in a *Reminders* status for the advisor.
4. No match → leave as New case for a human.
5. Fallback: Sidekick merge suggestions for same-sender duplicates.
Caveats: AI extraction confidence varies by format — collect 10–20 real
samples per sender format before tuning; keep a human check on the first
weeks; workflow AI blocks consume credits (AI columns on Tickets don't).
If logic outgrows workflows, a platform agent triggered on create can do the
lookup and linking.

### P3 — Third parties on a case (installer, homeowner, supplier)
- Reply with edited To/CC, or **Send new email** from the ticket → separate
  thread, logged on the same ticket; subject is free on a new email → put the
  case ref there.
- Keep third-party contacts in columns (or a Contacts repository in the same
  workspace for auto-suggest).
- Phone calls → internal note / call summary on the timeline.
- UAT: confirm replies from every party land on the ticket (L4).

### P4 — Case reference
Auto number (or formula on Item ID) with a client prefix. It is a label for
humans; threading doesn't use it. Show it in the acknowledgement body and
signature (subject can't be edited on replies — L2).

### P5 — Linking tickets to assets spread over many boards
- Match recipe: one target board per recipe; fine for 1–3 boards.
- Many boards → Find matching item in a workflow per board group, or a single
  asset register (repository board or Data Set on Enterprise) as the lookup
  table. Needs a normalised key present on both sides (e.g. site code + plot
  number). Address-only matching is unreliable; extract both.
- Connect column limit: ≤60 linked boards per column (ENT).

### P6 — Downstream work hand-off
Status/category on ticket → create item on work board + connect → mirror the
work status back to the ticket → ticket stays open (paused SLA if contract
allows) until work completes.

### P7 — SLA from a contract
- Response SLA: start create, stop on first agent response status.
- Resolution SLA: start create, stop Resolved; pause only if the contract
  allows (customer-wait clauses).
- Calendar-hour contracts → 24/7 mode.
- About-to-breach → owner; lead-0 workflow → escalation to lead.
- Auto-acknowledgement may or may not count as "acknowledged" contractually —
  decide explicitly; never auto-ack no-reply/system senders.

### P8 — Phasing
Phase 1: one inbox, observe mode (channel connected, team keeps replying from
Outlook for 1–2 weeks while triage is tuned) → reply-from-monday cut-over.
Phase 2: further inboxes. Phase 3: portal, KB, Service AI agents.
Observe mode caveat: replies sent from Outlook during observe mode are
outgoing and won't log on tickets; incoming replies still thread if they
reach the channel.
