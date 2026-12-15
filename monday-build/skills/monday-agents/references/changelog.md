# monday-agents — confirmed release changelog

Dated log of confirmed Agent feature releases, newest entry first, fed
automatically by `weekly-pulse` each time it runs. Covers new agent capabilities,
trigger types, skill additions, org-sharing changes, and any confirmed bugs or
regressions that affect agent reliability. For platform incidents that cut across
all AI features, see `../monday-scaling-watch/references/changelog.md`.

## 2026-12-11 to 2026-12-15

- **Agents can edit Vibe apps (B)** — monday agents can read and change a Vibe app's code with the permissions of the user they act for; only app owners and editors can save.
  Source: Eliyahu Many, #ask-vibe-ai, 15 Dec 2026 10:27 CET
- **External agents still Beta (B)** — "Bring Your Own Agent is currently in Beta"; a connected agent has no access until granted per asset; no extra cost for now.
  Source: https://support.monday.com/hc/en-us/articles/36885999990930 (last modified 5 Nov 2026)
- **AI Brain wiki instructions were cut at 4,000 characters — fixed (C, unverified)** — Rules near the end of a long wiki were dropped silently. Re-test agents with long instructions.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13782992208

## 2026-12-01 to 2026-12-11

Owner post (B), board digests (C, unverified) and #ask-ai-agents (D, unverified).

- **Safe by default: writes need approval (B)** — Agents now ask before they create, edit or delete anything in external platforms (Gmail, Slack, MCP tools). Reads run without a prompt. Default for all agent integrations; users can change it. Patch proposed for the "Recent capabilities" list in SKILL.md.
  Source: Rona Neev https://monday.slack.com/archives/C0AR4A570F8/p1796807152329829
- **Agents run inside Make scenarios (C, Beta)** — A Make scenario fires when someone chats with, @mentions or assigns the agent; the agent replies. Bridge to apps with no native integration.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13694002557 ; https://community.make.com/t/feature-spotlight-run-monday-com-agents-in-your-make-scenarios/121141
- **Add agents from the board prompt (C)** — Fully released.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13724958336
- **Slack setting: stop picking up untagged thread follow-ups (C)** — Default on (agent keeps replying in threads it joined).
  Source: board https://monday.monday.com/boards/18411697232/pulses/13739452866
- **Group chats with people and agents (C, internal only)** — monday.monday only; not client-facing.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13683005585
- **Agent inventory and agent activity via API: not for customers (D, unverified)** — `custom_agents` with `include_all_account_agents` exists only in the unstable `dev` API behind a flag that is off for customers; the audit log can't be filtered to agent actions.
  Source: #ask-ai-agents, 7 Dec 2026
- **⚠️ Role restriction not enforced (D, unverified)** — An Enterprise customer reports a user whose role is excluded in AI permissions can still create agents. Support ticket route; agents team looped in. Check AI permissions on the account before promising role-based control.
  Source: #ask-ai-agents, 7 Dec 2026

## 2026-11-30 to 2026-12-01

Owner post (grade B) plus board digests (grade C, unverified).

- **Chats and activity: Expand view and mark read/unread (B)** — One table of every run with trigger, credits used and time; search, filter, rename or delete own chats; flag runs as unread. Useful for per-run credit checks.
  Source: Meira Wislovsky, #ai-agents-product-updates, 30 Nov 2026
- **Human-in-the-loop approval cards render in Slack (C, unverified)** — Approve/reject an agent's sensitive action from the Slack thread.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13652506049 (cites #ai-agents-product-updates)
- **Workspace 2.0 features for all agents, not only workspace agents (C, unverified)** — Release Board card says fully released in November.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13667955411
- **Ownership transfer — tier unclear (C, unverified)** — A 25 Nov digest says it is rolling out to Enterprise; the 9–16 Nov entry below says admins on all tiers. Check the account before promising it.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13637854937
- **MCP baseline (A)** — Agent tools in the monday MCP as of 2026-12-01: create_agent, manage_agent (create, get, update, delete, activate, deactivate, run), manage_agent_jobs / _knowledge / _skills / _tools / _triggers, list_agents_in_account (with credits used), agent_catalog, connect_external_agent. Built-in tools selectable: notetaker, web_search, browser_agent, image_generation, kremer, bigbrain.

## 2026-11-16 to 2026-11-30

Slack Q&A (grade D, unverified).

- **Shared-agent credits are charged to the creator (open question)** — A customer reported that all credits from colleagues' queries on a shared agent were attributed to the agent's creator, with no per-user limit. No owner answer seen as of 23 Nov. Do not promise per-user credit control on shared agents.
  Source: Slack #ask-ai-agents https://monday.slack.com/archives/C0A8K7NDS8L/p1795430987315729
- **API triggers with text ids** — fix merged 23 Nov: triggers created with ids sent as text never fired; after deploy new ones work, existing ones need recreating until a backfill runs.
  Source: Slack #ask-ai-agents https://monday.slack.com/archives/C0A8K7NDS8L/p1795425507061269
- **Embedding an agent in a Vibe app** — not available; trigger the agent through the board (status change, mention, update) and let the app read the reply (Vibe FAQ, Nov 2026).

## 2026-11-09 to 2026-11-16

Board/Slack digests (grade C/D, unverified); confirm against the Release Board before promising.

- **Proactive agents** — Daily 9:00 digest cards from yesterday's activity; nothing runs without user approval; per-suggestion mode: ask / auto / stop.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13552907221); Slack #ai-agents-product-updates (2026-11-12)
- **Agent City** — Directory to browse and install pre-built agents.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13501818774)
- **New connectors** — Google Gemini, TikTok Ads, Slack. Gemini stated "all accounts".
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13501819072, https://monday.monday.com/boards/18411697232/pulses/13501819174)
- **BigBrain MCP tools for agents** — Full suite (analytics, GitHub, Salesforce, NetSuite etc.). Internal monday use; not a client capability.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13522756097)
- **Agent-created MCP workflows hand off to the user** — Confirmation card and auto-opened automation page.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13532813215)
- **Q&A (grade D)** — Shared agents: board actions run as the agent's own agent user scoped to owner-granted boards/docs, not the triggering user; integrations (Slack, email) run on owner credentials; shared users can chat/trigger but not edit setup. Guests cannot be given agents (WhatsApp use case blocked). Relevant to client AI assessments.
  Source: Slack #ask-ai-agents (2026-11-15 to 11-16)

## 2026-10-19 to 2026-10-26

All items below are board/Slack digests (grade C/D, unverified); confirm against the Release Board before promising.

- **Agent ownership transfer — released (admins, all tiers)** — Admin can reassign an agent when its builder leaves; no rebuild. Use in handover and governance answers.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13378639779); Release Board (https://monday.monday.com/boards/8084368131/pulses/13184172117)
- **Agent wait and resume — released** — Agents pause mid-task and resume later (follow-ups, reminders, watchdog patterns).
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13333622285)
- **Entity Retrieval sub-agent — UNVERIFIED-CONFLICT** — Board (25 Oct): Beta, 25% of users, heading to GA, ~5% task-completion gain in early evals. Slack #ai-agents-product-updates (20 Oct): "in GR/GA". Do not state GA until the Release Board confirms.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13378709497); Slack #ai-agents-product-updates (2026-10-20)
- **Standalone Brains — UNVERIFIED-CONFLICT** — Board status "Released", but text says available on account 5 (monday.monday.com) only; Slack and Google Drive sources planned. Treat as not GA. One brain, many agents; upload PDF/TXT/MD.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13343952326)
- **Workspace as agent context — GA** — 779 agents created with workspace context in week one (~2% of new agents). context.md launch mentioned; no in-product discovery yet.
  Source: Slack #ai-agents-product-updates (2026-10-22)
- **Interactive UI in chat — Beta (limited)** — Kanban, workload heatmaps, board item lists, daily briefings; 45+ components and canvas mode announced as next.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13333625840)
- **Dedicated Slack apps per agent — Beta, rolling out.**
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13333623381)
- **Suggestion Carousel — released, all tiers** — Board-open suggestions of relevant agents; helps adoption.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13382888531)
- **HubSpot tools for agents — released** — Search/update deals, contacts, companies, tickets; create tasks, notes, segments; human approval required.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13354734126)
- **Reliability** — Tool-request schema validation and smarter rate-limit rejections live; streamed thinking restored to 100% after a bug.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13378680340, https://monday.monday.com/boards/18411697232/pulses/13354738041)
- **Known bug (fix rolled out 25 Oct, post-check pending)** — `update_assets_on_item` reported success while the file column stayed empty; two Ignite flags at 100%.
  Source: Slack #ask-ai-agents (2026-10-25)
- **Not supported** — Dynamic per-item/per-board agent access is not supported and not on the roadmap (workspace-level access is the answer).
  Source: Slack #ask-ai-agents (2026-10-26)

## 2026-10-12 to 2026-10-19

- **Agent admin governance for sharing — released** — Admins control how agents are shared org-wide (approval flows, visibility). Extends the 22 Sep Org Directory work; treat as one governance story, not two features.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13323267895); CCO update (https://monday.monday.com/boards/9970212055/pulses/13320530381)
- **Agents can delete items and respect item viewing restrictions — released** — Previously create/update only. Agents now only access items they are allowed to see.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13323185596); CCO update (https://monday.monday.com/boards/9970212055/pulses/13320493607)
- **Builder UI changes** — Activity tab removed (chats + run history in one view); Brain tab renamed Profile; Instructions renamed Identity. Use the new names when guiding builds.
  Source: Slack #cco-enablement-updates (2026-10-19)
- **Knowledge controls** — Workspace-level knowledge context in one click (public boards/docs only; live on monday.monday, customer rollout from ~week of 19 Oct). Brain board item filtering (group, status, dropdown, tags, people, checkbox, text; auto re-sync). Brain Slack thread filtering by sender/text.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13179355973, https://monday.monday.com/boards/18411697232/pulses/13263116362, https://monday.monday.com/boards/18411697232/pulses/13285480379)
- **Channels** — Facebook Messenger live. Agent Phone v2 (outbound calls; old desktop voice removed) — Slack says phone beta is Israel and US only, so not usable for EMEA yet. Slack @mentions + rich formatting.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13297281776, https://monday.monday.com/boards/18411697232/pulses/13297283824); Slack #ai-agents-product-updates (2026-10-14/15)
- **External apps can send work to agents via API** (personal API token; external runs cannot change agent setup).
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13297282151)
- **Other** — Org-wide agent templates (save/remove); chat uploads up to 35MB PDF / 50MB files, 8 per message; DocuSign MCP available to agents.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13297279328, https://monday.monday.com/boards/18411697232/pulses/13297281550, https://monday.monday.com/boards/18411697232/pulses/13263091187)
- **⚠️ Unverified:** SharePoint/OneDrive for agents is logged "Released" on the board, but its source card is still "in progress" — confirm before promising. Google Drive has no triggers for agents (actions only); fallback is a scheduled agent job that checks for changes.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13225957279); Slack #ask-ai-agents (2026-10-19)
- **⚠️ Bug (active):** Agent CTA buttons can mismatch the reply text (reported 19 Oct, under investigation).
  Source: Slack #ask-ai-agents (2026-10-19)

## 2026-09-21 to 2026-09-28

- **HubSpot integration for AI Agents** (GA on monday AI Platform; broader product rollout TBC) — Agents can now connect to HubSpot as a tool: read/write contacts, companies, deals, sync pipeline stages, coordinate workflows across monday.com and HubSpot. Key AITP pitch: cross-system agentic automation for CRM clients running both tools.
  Source: Slack #cco-enablement-updates (2026-09-27, https://monday.monday.com/boards/9970212055/pulses/13143986867/posts/5581950345)
- **Agent Org Directory governance — Phase 2 (sensitive actions) shipping ~Oct 5** — Phase 1 (publish/require-approval controls) landed Sep 22. Phase 2 adds governance for sensitive agent configurations. Watch #ai-agents-product-updates for confirmation.
  Source: Slack #ai-agents-product-updates (2026-09-22, previously logged)
