# monday CRM canonical model

Sources and grades in `crm-capabilities.md`. Default boards come with every monday CRM
account ("entity boards"); their core boards and columns "are unable to be deleted
or duplicated" (support, B).

## Entity boards

| Board | Archetype | Unit | Default structure (support, B) |
|---|---|---|---|
| Leads | PROCESS (intake + qualification) | one prospect | 15 columns: Owner, Status, Indications, Company Name, Lead score, Email, Title, Specific role, Region, Phone, Location, Estimated Employees, Estimated Licenses, Last update, Comments. Status labels: New Lead, Attempted to contact, Contacted, Qualified, Unqualified. Groups: New Leads, Qualified Leads, Disqualified. |
| Contacts | REPOSITORY | one person | email, phone, title, company, location; Connect Boards to Account and to Deals. |
| Accounts | REPOSITORY | one organisation | company record; contacts auto-associated (account association). |
| Deals | PROCESS (pipeline) | one opportunity | 7 columns: Stage, Owner, Contacts, Deal Value, Expected Close Date, Close Probability, Forecast Value (`{Deal Value}*{Close Probability}`). Groups: Active Deals, Closed Won. Pipeline view built in. |
| Activities | LOG | one call, meeting, email, task | fed by Emails & Activities; custom activity types. |
| Optional | | | Products (catalog), Quotes & Invoices (locked board; line items as read-only subitems), post-sales/onboarding (often a WM process board). |

## Ultimate (ENT) solution template

The ENT CRM template (installed via Bigbrain + template store, see SKILL.md)
ships a fuller set with automations pre-wired, including **Opportunities**
(the deals pipeline), **Sales Targets** and **Sales Activities** boards and
dashboards that depend on reps being assigned in that order. The MCP setup tool
and support articles call the pipeline "Deals"; map the names before you write the proposal.

## Connections

- Contact → Account (Connect Boards, auto-filled by account association).
- Deal → Contacts, Deal → Account (add if missing), Deal → Products (if multi-product).
- Activities attach to the item timeline on every entity board.
- Won deal → onboarding/delivery item in WM (automation or workflow), linked back.

## Lead conversion

- "Move to contacts" button in the Leads board's "Create a contact" column: by
  default the item is **moved** from Leads to Contacts (support, B).
- Typical rule set: qualify → move to Contacts → link or create Account →
  create Deal in the first stage, owner = lead owner. Decide whether the Leads
  item survives (history) and which fields map across.
- Pure account-management businesses can drop Leads (the MCP setup tool supports
  this via `boardSet`).

## Patterns

- **Multiple motions**: different stages, fields or owners → separate deal boards;
  same process, different segment → one board + column + views.
- **Repeat business**: Account is the anchor; each order or renewal is a new Deal.
  Renewals with fixed dates → separate Renewals pipeline with date automations.
- **Multi-product deals**: Products board + Connect, or subitems for line items;
  Quotes & Invoices when they need documents.
- **Account hierarchy** (parent and branches with roll-ups): native feature is
  Ultimate-only and alpha (Nov 2026, GA planned early Q1 2027); otherwise a
  self-connect "Parent account" column. The MCP setup tool does not model
  nested client-of-client accounts.
- **Partners/channel**: Partners board (REPOSITORY) connected to Deals.

## Anti-patterns

- A custom "Clients" board next to the Accounts entity board.
- One deal board per rep or per region.
- Copying every field from HubSpot/Salesforce. Audit usage first.
- Stages that describe activities ("call scheduled") instead of outcomes.
- Status columns for things that should be connections (a "Company" text column instead of Account).
- Forecasting without close dates or probabilities maintained.
- The same person on two boards (e.g. Leads and a second contacts board):
  each item has its own Emails & Activities timeline; they don't merge (D, #ask-crm 7 Dec).
- Moving a workspace from WM to CRM is not a feature; boards are moved or rebuilt (D, #ask-crm 2 Dec).
