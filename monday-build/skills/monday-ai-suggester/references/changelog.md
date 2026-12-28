# monday-ai-suggester — confirmed release changelog

Dated log of confirmed AI feature releases, newest entry first, fed
automatically by `weekly-pulse` each time it runs. This skill still pulls
fresh data every time it runs (Step 2 in SKILL.md) — this log is a
quick-start baseline, not a replacement for that pull.

## 2026-12-21 to 2026-12-28

Additions to the idea baseline (C unless noted). Still pull fresh per Step 2.

**Workflows**
- Slack block that sends a message and waits for a reply before continuing (Released, 16 Dec): approvals and check-ins in Slack.

**Vibe**
- Time-based automations (gradual release; B): scheduled KPI refresh, reminders, digests, recalculation inside a client app.

**Notetaker + agents**
- Meetings searchable from Sidekick, agents and Claude via MCP (Released): agent reads the latest client meeting and drafts next steps onto the project board.
- Meeting library: rename, label, lists, filters, search (Released).

**Agents**
- Guests cannot trigger or use agents (B-ish, support answer 28 Dec): suggest a narrow board trigger (e.g. a "Needs agent" status set by the guest) instead of mention-triggers or scanning every update.

## 2026-12-01 to 2026-12-11

Baseline for idea generation (B where noted, else C/D unverified). Still pull fresh per Step 2.

**Agents**
- Safe-by-default writes (B): reads free, writes need approval — lowers the bar for connecting Gmail/Slack/MCP tools.
- Agents inside Make scenarios (Beta): reach any app without a native integration.

**Workflows**
- Loop blocks (gradual from 7 Dec): batch per-item work in one workflow.
- JSON Parser block (Released): webhook/API payloads to columns without Code.
- Choose LLM per AI block (rolling out): heavy model for reasoning, light for classification.

**Vibe**
- Slack/WhatsApp notifications (Released) and background apps (Beta): digests, threshold alerts, approval pings without opening the app.
- External users (auth beta mid-Dec): partner/vendor portals — don't promise before it ships.

**Docs / Sidekick**
- "Turn doc into" (Beta): meeting notes → action items/brief.

## 2026-10-19 to 2026-10-26

Board/Slack digests (grade C/D, unverified).

**Agents**
- Wait and resume: follow-up, onboarding and watchdog agents.
- Interactive UI in chat (Beta): daily briefing and workload views.
- Suggestion Carousel: adoption lever for accounts with many agents.
- Standalone Brains: shared policy brain across department agents, but not GA (single account).
- HubSpot tools (approval-gated) for pipeline-review and ticket agents.
- Ownership transfer for handover; Entity Retrieval for reporting agents (status conflict, see `../monday-agents/references/changelog.md`).

**Credits**
- Per-block credit visibility and self-serve top-ups; usable in AITP credit-budget conversations. Detail: `../monday-ai-advisor/references/changelog.md`.

**Vibe / Sidekick**
- Vibe version history (Beta) and Vibe calls excluded from the daily API limit (unverified). Sidekick prompt autocomplete at 10%.

## 2026-10-12 to 2026-10-19

**Agents**
- Governance (admin sharing), delete items + viewing restrictions, workspace knowledge, Brain item/Slack filters, external API trigger, Messenger, Phone v2 (IL/US only), org templates, DocuSign MCP. Detail: `../monday-agents/references/changelog.md`. SharePoint/OneDrive unverified.

**Sidekick**
- Mentions picker at 100%; orchestration across Vibe/Agents/Workflows is internal only. Detail: `../monday-sidekick/references/changelog.md`.

**AI in Automations**
- Get Webhook Data, Categorize with AI, block search by intent. Detail: `../monday-workflow-architect/references/changelog.md`.

**Vibe**
- No new releases; Q&A signals only. See `../monday-vibe/references/changelog.md`.

**General AI**
- Notetaker MEDDICC/BANT template language bug (fix pending); dark-mode email fix shipped; CRM AI Suggestions Permissions at 100%.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13285463176, https://monday.monday.com/boards/18411697232/pulses/13319893858)

## 2026-09-21 to 2026-09-28

**Agents**
- **HubSpot integration** — Agents on the monday AI Platform can now read/write HubSpot contacts, companies, deals and sync pipeline stages. Broader product availability coming. Strong AITP use case for clients running CRM alongside monday.
  Source: Slack #cco-enablement-updates (Sep 27)

**AI in Automations / Workflows**
- **Workflow MCP reliability improvement** — Field configuration via MCP now significantly more reliable: ~14% fewer expert calls per turn, 17% faster per call, total expert time per workflow build dropped from ~267s to ~193s. Less relevant to end-users, but reduces build time when using MCP to construct workflows for clients.
  Source: Slack #ai-workflow-group (Sep 22–27, Lior Lamachinsky)

**Vibe**
- **ENT-readiness signal** — Internal stakeholder (Gal Amid Hahn, product-adjacent) described Vibe progress as "big news to make our deals happen" in context of Enterprise readiness. No feature detail yet — watch #ask-vibe-ai.
  Source: Slack #ask-vibe-ai (Sep 22)

**Platform context**
- AI feature shutdown rates at Enterprise (internal stat, Sep 27): 18% of ENT members blocked from Agents, Vibe 9%, AI Blocks 8%, Notetaker 7.5%, Sidekick 6%. Useful for AITP scoping conversations to calibrate where governance friction lives.
  Source: Slack #ai-workflow-group (Ziv Pitshon, Sep 27)

## 2026-09-17 to 2026-09-24

**Agents**
- **Item view + column view permissions — FIXED (Sep 23)** — Resolves the bug
  flagged last week. Column view: full release. Item view: gradual rollout.
  ~11,900 blocked runs/week eliminated. Agent as board owner = sees all items;
  as member = tagged items only.
  Source: Slack #ai-agents-product-updates (https://monday.slack.com/archives/C0AR4A570F8/p1790085385603429)
- Enterprise Agent Org Directory governance: admin controls for who can publish
  to the org directory, require-approval flow. Phase 1 (non-sensitive) Sep 22,
  Phase 2 (sensitive) Oct 5.
  Source: Slack #ai-agents-product-updates (https://monday.slack.com/archives/C0AR4A570F8/p1789573964699209)
- Agent audit log: 11 agent lifecycle events (create/edit/delete/activate)
  now in Enterprise Audit Log, queryable via `custom_agents` on dev API.
  Source: Slack #ask-ai-agents RanDow thread (Sep 24)
- **⚠️ Incident (resolved):** Agent chat interface down Sep 23; fix deployed
  and confirmed Sep 24.

**Sidekick**
- **⚠️ Bug (active): Email sends fail when multiple Gmail accounts connected.**
  No sender picker; generic error. Workaround: one Gmail account only until fix.
  Source: Slack (https://monday.slack.com/archives/C09MKR01006/p1789912642892649)

**Vibe**
- "Request to publish" approval flow live (admin-controls publishing).
  See `../monday-vibe/references/changelog.md` for detail.

**AI in Automations**
- Outlook Human-in-the-Loop block available — matches Gmail HitL (internal
  only, not yet client-facing). Slack + WhatsApp HitL planned next.
  Source: monday board (https://monday.monday.com/boards/18411697232/pulses/13123555706)

**Enterprise / Scale**
- EWM Enterprise Reports beta open (~45 clients by Oct, GA Jan 2027).
  Advanced portfolio reporting beyond current dashboards.
  Source: monday board (https://monday.monday.com/boards/8084368131/pulses/11335680519)

## 2026-09-14 to 2026-09-21

**Agents**
- Org Agents Directory live for non-enterprise; Enterprise Phase 1 (non-sensitive)
  live Sep 17, Phase 2 (sensitive) rolling Oct 5. Build once, share org-wide
  with admin approval. Source: Slack (https://monday.slack.com/archives/C0BVCD6E01X/p1789573964699209)
- Agent Runner + Builder unified; new centralized layout. Gradual rollout Sep 20.
  Source: Slack (https://monday.slack.com/archives/C0AR4A570F8/p1789658859501239)
- CRM new agent experience expanded to ~30K paying accounts. Enterprise batch next.
  Source: Slack (https://monday.slack.com/archives/C0ATP5V1HD1/p1789627763237029)
- **⚠️ Bug (active):** Agents fail with "item not found" on boards with item-level
  view permissions, even when agent is board owner. Enterprise accounts. No workaround.
  Source: Slack (https://monday.slack.com/archives/C08TDLN8F1P/p1789423875414219)
- Agent billing bug resolved: Sep 12–15 overcharge fixed. Sessions back to normal.
  Source: Slack (https://monday.slack.com/archives/C09R0JABFLH/p1789546103005419)

**Vibe**
- Stop Button — fully released, all tiers.
- Memory — full release confirmed all tiers.
- AI Image Generation — 100% global (US/EU/AU/IL). ~<10 credits per image.
- Duplicate + replace boards — fully released, all tiers.
- External API calls — confirmed fully released, all tiers.
- See `../monday-vibe/references/changelog.md` for full detail and sources.

**AI in Automations**
- "if text matches" condition block released to all — multi-path routing in one
  block, no stacked yes/no conditions.
  Source: monday board (https://monday.monday.com/boards/183946105/pulses/13068746907)

**General AI / Commercial**
- AI Credits one-time top-up live globally (non-US first, US following).
  Source: Slack (https://monday.slack.com/archives/C0B9X0MQ6TU/p1789546381744349)
- monday MCP live on Google Gemini (consumer + Workspace) and all Google apps.
  Source: Slack (https://monday.slack.com/archives/C0AUP2SHTH7/p1789623103319309)

## 2026-08-31 to 2026-09-07

**Agents**
- Sub-item retrieval now works — agents can finally see and reason over
  sub-item data (previously invisible to them). Relevant for any client demo
  with parent/sub-item structures (CRM activities, task breakdowns, tickets).
  Source: monday board (https://monday.monday.com/boards/18411697232/pulses/12984623213)
- Org Agent Directory is live — agents shareable org-wide instead of stuck on
  one person's account; rolling to non-Enterprise accounts this week,
  Enterprise admin controls (permissions/approval) coming soon. Good
  governance answer for Enterprise prospects worried about agent sprawl.
  Source: monday board (https://monday.monday.com/boards/18411697232/pulses/12965734623)
- "Unified Engine" backend consolidation (setup + run merged into one system)
  rolling out to customers this week — no visible UX change expected, but a
  likely explanation if a client reports subtly different agent responses.
  Source: Slack (https://monday.slack.com/archives/C0A8K7NDS8L/p1788254617784019)

**Sidekick**
- No new feature releases this week — Telegram/WhatsApp access (logged last
  week) is still the latest.

**Vibe**
- Password protection for public apps is now live (not just roadmap), app
  building now consumes AI credits, and multi-editor support is still 1-2
  weeks out. See `../monday-vibe/references/changelog.md` for full detail and
  sources.

**AI in Automations**
- AI Workflows Chat-to-Build via Sidekick — fully released, all tiers.
  Describe a workflow goal in natural language; Sidekick/MCP plans,
  configures, and validates it. Strong AITP demo for non-technical
  stakeholders. Source: monday board (https://monday.monday.com/boards/18411697232/pulses/12965724886)
- MCP OAuth Block for AI Workflows — full release. Workflows can now
  authenticate to any OAuth-protected third-party app (Google, Salesforce,
  etc.), not just token-auth services. Opens native-integration demos for
  security-conscious Enterprise clients on SSO stacks.
  Source: monday board (https://monday.monday.com/boards/18411697232/pulses/12943761290)
- AI Workflow Manual Trigger and Workflows Code Block also reached full
  release this week (on-demand triggering; custom code inside workflows for
  edge cases). Source: monday board (https://monday.monday.com/boards/18411697232/pulses/12965763141, https://monday.monday.com/boards/18411697232/pulses/12965763065)

## 2026-08-24 to 2026-08-31

**Sidekick**
- Now reachable from Telegram and WhatsApp (Released, gradual external
  rollout). Users connect via a barcode on the Personalization page and chat
  with Sidekick from their messaging app. Good pitch for field/mobile-first
  teams. Source: Slack (https://monday.slack.com/archives/C09MKR01006/p1787210037)

**Vibe**
- Connects to any external API (token auth) + Bring-Your-Own-Model
  (Gemini/Claude/OpenAI). Source: monday board (https://monday.monday.com/boards/8084368131/pulses/12928960931)
- AI Plan Mode — proposes app options/features/flowchart before building.
- Memory — apps retain context across sessions (gradual release).
- Sketch Your App — generates an app from a drawn/uploaded sketch (fully released).
- Board Editing Subagent — can now edit existing boards, not just create new ones (fully released).
- See `../monday-vibe/references/changelog.md` for full detail and sources on all of the above.

**AI in Automations**
- Formula columns are now usable as context for AI blocks (Beta, limited
  access) — AI blocks in workflows can read calculated values, enabling
  automations that react to computed thresholds (e.g. a risk score).
  Source: Slack (https://monday.slack.com/archives/C09PR4UAUDS/p1787666818583319)

**Agents**
- No new feature releases this week — Slack traffic in #ask-ai-agents was
  mostly account-level support questions (enabling AI agents, credit
  visibility, model version rollback), not new capability.
