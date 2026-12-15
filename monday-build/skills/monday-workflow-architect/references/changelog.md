# monday-workflow-architect — confirmed release changelog

Dated log of confirmed Workflow Builder and Automations releases, newest entry
first, fed automatically by `weekly-pulse` each time it runs. Covers new
workflow blocks (condition, action, AI, delay, HTTP/MCP), changes to trigger
types, new automation recipes, changes to automation limits or caps, and
confirmed bugs or regressions in workflow execution.
For deep implementation detail on the advanced blocks themselves (webhook,
Code, HTTP, MCP, JSON, loops) - evidence grades, cookbook patterns, failure
triage - see `monday-workflow-specialist/references/changelog.md` and its
`evidence-ledger.md`. Both changelogs are fed by the same weekly-pulse run and
share one claims ledger (`weekly-pulse/references/audit/claims.csv`).

## 2026-12-11 to 2026-12-15

The monday MCP tool list (A), support articles with modified dates (B), Release Board cards (B), board digests (C) and #ask-ai-workflows (D, unverified).

- **`invoke_workflow_expert` is back in the monday MCP (A)** — Exposed again with `mode` live|draft next to `invoke_workflow_updater` and `invoke_workflow_reader`; still no publish tool. SKILL.md says the expert is gone; patch proposed, not applied. A directory review flagged expert and reader as duplicates (D), so expect more changes.
  Source: monday MCP tool list, read 2026-12-15
- **Standard plan: 3 active workflows on the monday AI work platform (B)** — Both support articles now agree: Standard 3, Pro 20, Enterprise 250 active workflows; 200 blocks per workflow; Owner / Editor / Viewer roles. AI blocks cost 8 credits per action, counted once per item per 24 hours.
  Source: https://support.monday.com/hc/en-us/articles/29544502265746 ; https://support.monday.com/hc/en-us/articles/11065311570066 (both last modified 2 Dec 2026)
- **LLM choice per AI block — sources disagree (B vs B)** — Release Board: Fully Released, all tiers. Support article (2 Dec): AI blocks use a fixed model. Do not promise it.
  Source: https://monday.monday.com/boards/18432545655/pulses/13237275538 ; https://support.monday.com/hc/en-us/articles/36207944364434
- **AI blocks run-history analysis with fix suggestions (B, gradual release)** — All tiers.
  Source: https://monday.monday.com/boards/18432545655/pulses/13237273252
- **Released, all tiers (B)** — Sticky notes on the workflow canvas; destination folder in the "Create from template" block; extra control over working days for date triggers.
  Source: https://monday.monday.com/boards/18432545655/pulses/13647269601 ; https://monday.monday.com/boards/18432545655/pulses/13568308319 ; https://monday.monday.com/boards/18432545655/pulses/13570556980
- **Reported problems, unverified (D)** — `create_board_automation` (API version dev) returns USER_UNAUTHORIZED for every caller since 13 Dec, fix not confirmed. "Find matching item (multiple filters)" fails the run when nothing matches and has no not-found path. A "wait for" block missed changes made by an agent because the agent acted too fast (workaround: delay block). An Enterprise account at the 250 active-workflow limit had to ask for a manual increase.
  Source: #ask-ai-workflows, 11–15 Dec 2026

## 2026-12-01 to 2026-12-11

Owner posts and enablement (B), board digests (C, unverified), #ai-workflow-group (D).

- **AI credit repricing for automations (B)** — Released to all accounts 2 Dec. AI used in automations now shows under "Workflows and automations" on the AI credit usage page, and AI actions cost credits by how much AI work they do. About 220 sensitive accounts keep the old pricing. Per-action numbers not yet in a support article — don't quote them.
  Source: Chen Beber, #ai-workflow-group, 2 Dec 2026
- **Workflow roles and ownership transfer (B)** — Owner / Editor / Viewer roles; crowned members became Editors, people who only viewed became Viewers; owners can transfer a workflow without rebuilding it.
  Source: https://support.monday.com/hc/en-us/articles/41314631661586-AI-workflow-roles-and-ownership-transfer
- **Loop blocks: gradual release from 7 Dec (C, conflict)** — Repeat steps per item in a list; blocks inside loops are the final stage. The board marks it "Coming soon" while its source says release starts 7 Dec; check the account.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13704303946
- **Choose the LLM per AI block (C, conflict)** — Board says Released, its text says gradual rollout.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13693989859
- **Run history shows zero-action runs (C)** — A run that did nothing now appears; useful when a client says the workflow "isn't working".
  Source: board https://monday.monday.com/boards/18411697232/pulses/13693996918
- **Save drafts of live workflows (C)** — Persistent drafts, all tiers and regions.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13724965154
- **Auto fix for failed runs (D, internal only)** — "Auto fix" in Run history; the Smart builder explains the failure, proposes a fix, saves to a draft after approval. monday.com account only for now.
  Source: Ariel Kachevsky, #ai-workflow-group, 6 Dec 2026
- **Managed templates sync automations to every instance (C, Enterprise only)** — Update the recipe in the template, all instances inherit it.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13683030713
- **AI cost visualization on admin and Autopilot Hub usage pages (C)** — Fully released, all tiers.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13693989717

## 2026-11-30 to 2026-12-01

MCP tool list (grade A), owner post (grade B), board digests (grade C).

- **Roles: Owner, Editor, Viewer (A + B)** — Each workflow has one Owner who controls access, Editors who can change it, Viewers who can only look; ownership can be transferred. Available through MCP `manage_workflow_permissions` (list, add, set_role, remove, transfer_ownership). Owner says no regression against the old model. Whether this changes the "creator is the single point of failure" behaviour is not confirmed.
  Source: Ziv Pitshon https://monday.slack.com/archives/C050HR7DV46/p1795522873563839 ; doc https://monday.monday.com/docs/18441314929 (not read) ; monday MCP tool list 2026-12-01
- **Active-workflow caps re-checked (B)** — Standard 3, Pro 20, Enterprise 250 per the AI Credits article; "Get started with AI workflows" says Pro and Enterprise only, so Standard is unclear. 200 blocks per workflow still stated.
  Source: support.monday.com/hc/en-us/articles/29544502265746 ; .../11065311570066 (no modified dates visible)
- **MCP workflow tools unchanged since 30 Nov (A)** — updater, reader, create, validate, run-once, editor link, permissions; still no publish tool.
- **Sticky notes on the canvas — Released, all tiers (C)**; **AI section in the block menu — Released 26 Nov (C)**.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13652506591 ; https://monday.monday.com/boards/18411697232/pulses/13667955346

## 2026-11-16 to 2026-11-30

- **MCP tool change (grade A, schemas read 2026-11-30) - SKILL.md Part B rewritten** — `invoke_workflow_expert` and `publish_workflow` are gone. New: `invoke_workflow_updater` (changes one draft from numbered plain-language requests; structured statuses applied / clarification_needed / partial / failed; account picking via stepCredentials), `invoke_workflow_reader` (read-only questions about one workflow), `manage_workflow_permissions` (owner / editor / viewer sharing, like a board). Publishing now happens in the editor after `get_workflow_editor_link`. The updater has not been exercised on a real build yet.
- **Auto-fix of broken steps (owner post 25 Nov, grade B)** — changing a step, or duplicating a workflow and switching the trigger board to one with the same structure, now auto-repairs dependent steps and shows the fixes. Makes "duplicate per board" cheaper; one trigger / one board per workflow still stands (multi-board trigger ask of 23 Nov in #ask-ai-workflows is unanswered).
  Source: https://monday.slack.com/archives/C0BG0BT74G1/p1795611654392609
- **Owner posts confirm the digest items below (now grade B)** — If conditions are met (10 Nov), Human approval via MS Teams (3 Nov), subitem parity (3 Nov), loop "Max 500" label (3 Nov: only "Get all..." blocks cap at 500), Notetaker summary trigger (17 Nov), batch-action warning at 100+ items / 100+ automations (17 Nov), Every Time Period options (22 Nov, gradual release), per-block feedback in product (22 Nov), "Get all connected items of a subitem" block (22 Nov).
  Source: #ai-workflows-product-updates (C0BG0BT74G1), #partners-workflows-updates https://monday.slack.com/archives/C084VE8H0KU/p1795085112299659
- **If block with fixed conditions — Released, all tiers** (grade C, Release Board card as source).
  Source: board https://monday.monday.com/boards/18411697232/pulses/13590745400
- **Human Approval via MS Teams — Released** — approvers need no monday seat (grade C).
  Source: board https://monday.monday.com/boards/18411697232/pulses/13610868019
- **Notetaker trigger "When Notetaker summary is ready" — Released** — outputs summary and action items directly; does not fire if no summary exists (grade C).
  Source: board https://monday.monday.com/boards/18411697232/pulses/13567400861
- **Every Time Period trigger** — working-days-only option and monthly patterns (first/last working day, every 2nd Monday); uses the company default schedule; gradual release (grade C).
  Source: board https://monday.monday.com/boards/18411697232/pulses/13610923186
- **Loop block** — "Max 500" label removed; digest says the loop engine has no iteration limit (grade C, unverified).
  Source: board https://monday.monday.com/boards/18411697232/pulses/13610868021
- **Operations** — Autopilot Hub filters workflows by triggering board; batch actions warn before triggering many automations (grade C).
  Source: board https://monday.monday.com/boards/18411697232/pulses/13610884713 ; https://monday.monday.com/boards/18411697232/pulses/13610870801

## 2026-11-09 to 2026-11-16

Board digests (grade C, unverified).

- **Subitem parity for automation triggers and wait blocks** — Fully released, all accounts.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13532777709)
- **Notetaker mobile recordings fire "When notetaker ends"** — Transcript passed to agent step; ~220 runs/24h.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13552908929)
- **monday Service Send and Wait block** — 100% all regions.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13552945926)
- **Agent-created workflows hand off with a card and auto-open** — Fully released.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13532813215)

## 2026-10-19 to 2026-10-26

- **AI blocks credit consumption visibility — released** — Per-block credits visible in workflows. Revisit the "credit consumption isn't visible per-workflow" line in `limits-and-failure-modes.md` (proposed, not applied) (grade C/D, unverified).
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13382813999)
- **Block search by intent — released, all tiers.**
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13382888645)
- **Loop build funnel (internal data, 26 Oct)** — 3,858 workflows added a loop; 51% published, 42% ran successfully. Failures happen while building; start with a list step ("Get all items"), otherwise users delete the loop (grade D).
  Source: Slack #ai-workflow-group (2026-10-26)

## 2026-10-20 to 2026-10-23

- **Resolved: "revisit limitations" flag from 12-19 Oct.** Webhook-in (Get Webhook Data / "When a webhook is received") is a Workflow Builder item; it does **not** change the classic-Automation limits. The Workflow Builder claim that changed is the trigger list: **"When person assigned" is now listed** (planner, grade A, 2026-10-23). One root trigger / one board per workflow re-confirmed.
  Source: invoke_process_planner (2026-10-23); see `blocks-catalog.md`
- **Blocks confirmed by the planner:** webhook trigger, manual trigger, Categorize with AI + if text matches, Code, HTTP request, Run any MCP action, Wait for duration, loop pair, email send-and-wait (Gmail/Outlook; no Slack).
  Source: invoke_process_planner (2026-10-23)
- **New MCP tools not in the skill before:** run_workflow_once, get_workflow_run_once_status, stop_workflow_run_once, get_run_once_trigger_entities, get_workflow_editor_link. Behaviour of the run-once tools unverified.
  Source: monday MCP tool list (2026-10-23)
- **Field reports (grade D, mostly unanswered):** archive of trigger item deactivates the workflow; Find Matching Item column bug; code-block intermittent failures; Chat-to-Build condition with phantom cases; SharePoint/OneDrive/Salesforce-search block instability; Platform API 2026-10 may break the builder's mention picker. Detail in `limits-and-failure-modes.md`.
  Source: Slack #ask-ai-workflows (https://monday.slack.com/archives/C050HR7DV46), 7-23 Oct
- **Developer release notes 2026-10 (page modified 2026-10-13):** no Workflow Builder entries. Relevant API items: `board_automations` query + `delete_board_automation`, activity-log `triggering_flow_id`/`triggering_flow_type`, AI column mutations, `run_prompt`.
  Source: https://developer.monday.com/api-reference/docs/release-notes#2026-10

## 2026-10-12 to 2026-10-19

- **Get Webhook Data block — released** — External systems can trigger AI workflows via webhook. Revisit the "no data beyond trigger" and "smaller trigger catalog" limitations in SKILL.md (verify before editing).
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13319899275)
- **Categorize with AI block — released, all tiers** — classify text and route to downstream branches.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13319899553)
- **Block search by intent — fully released, all tiers.**
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13285518619)
- **Single-user draft experience — live on account 5 only** — one user/one tab can edit a workflow at a time. Not yet confirmed for customers.
  Source: Slack #ai-workflow-group (2026-10-18)
