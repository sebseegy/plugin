# Build runbook

Mark each line: done / manual by client / not in scope / blocked (why).

## 0. Preconditions
- [ ] Optional prototype: install the "Perfect CRM" workspace template in monday-demo-eu1, adapt it with the client's terms, show it, then rebuild in the client account (or `monday-build-replicator`).
- [ ] Design approved (link). Plan confirmed: ____. CRM enabled on the account.
- [ ] Target account and workspace confirmed with Basti; write access confirmed. No MCP in the client account → build in a demo account, then `monday-build-replicator`.
- [ ] Existing boards listed (name collisions, data to keep).

## 1. Boards via MCP
- [ ] `propose-crm-setup` with `business_description`, motions (`extracted_facts.motionCandidates`, max 4), `boardSet`, currency, `workspace_id`.
- [ ] Refine (`refinements`: rename_board / remove_board / add_board) until it matches the design. Keep the newest `setup_token`.
- [ ] **STOP: show board names + workspace. Wait for an explicit yes in a later message.**
- [ ] `build-crm-setup` (`confirmed: true`, newest token, `workspace_id`; `acknowledge_existing_boards` only if the user agreed to extend a populated workspace).
- [ ] Read back each board with `get_board_info`; compare with the design; log differences.

## 2. Structure the tool doesn't finish
- [ ] Deal stages, colours, close probability per stage, Closed Won / Lost, lost reason.
- [ ] Extra columns per board (within the plan's column cap); item creation form with required fields.
- [ ] Missing connections (Deal → Account, Deal → Products), mirror columns.
- [ ] Lead conversion: "Move to contacts" + automations that create the deal and link the account.
- [ ] Duplicate rules (Manage duplicates); account association setting. Ultimate account from before 4 Apr 2025 → submit the "Account Association Turn On" form (board 9159194313) with your own email.

## 3. Views and reporting
- [ ] Pipeline / Kanban by stage; "My deals"; stale deals; closing this month.
- [ ] Forecasting view (stage, value, close date, owner); Targets if on the plan.
- [ ] Dashboard: Funnel, Deal Stages, Leaderboard, Sales Gauge, Activity tracker as discovery asked.

## 4. Automations (design in monday-workflow-architect)
- [ ] Lead assignment (round robin / territory). Stage-change tasks and notifications.
- [ ] Stale-deal and close-date alerts. Won → onboarding item in delivery workspace.
- [ ] Action quota checked against the plan.

## 5. Communication
- [ ] Emails & Activities: mailboxes to connect (each user connects their own; consent in their browser). Shared inbox if Pro+.
- [ ] Custom activity types. Shared email templates. Notetaker. WhatsApp numbers.
- [ ] Gmail contact import / calendar meetings import: **only if the user agrees, asked as its own question.**
- [ ] Sequences: drafted with `create-sequence` (created inactive). Activation and enrolment are the client's call.

## 6. Permissions
- [ ] Board permissions; private boards; who sees whose deals (manual; the setup tool doesn't enforce per-assignee privacy).

## 7. Data
- [ ] Import order Accounts → Contacts → Deals → Activities; legacy ID column; dedupe first; test with 20 rows.

## 8. Hand-over
- [ ] UAT cases for unverified behaviour. Admin guide via `monday-build-docs`.
