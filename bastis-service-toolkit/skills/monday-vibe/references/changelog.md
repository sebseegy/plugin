# monday-vibe — confirmed release changelog

Dated log of confirmed Vibe releases, newest entry first, fed automatically by
`weekly-pulse` each time it runs. Treat as *last known good* — this only
covers what weekly-pulse has caught so far, so still confirm anything
stakes-sensitive against support.monday.com and Slack per the main skill
instructions.

## 2026-11-09 to 2026-11-16

Board/Slack digests (grade C/D, unverified); confirm against support.monday.com before quoting to clients.

- **Admin governance for Vibe integrations and AI vendors** — Admins can allow/restrict specific integrations in Vibe apps and limit the AI vendor. Removes an Enterprise security/procurement blocker.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13501831382)
- **Public sharing plan gate rolling out** — "Anyone with a link" blocked on plans without public sharing. 100% EU/AU/IL, 50% US (15 Nov). Consistent with claim C014 (public apps Growth only); US not yet complete.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13552909205)
- **Sidekick builds Vibe apps and agents from prompts** — Sidekick-built apps: 45% opened within 3 days vs 30% direct build (internal data).
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13501831269)
- **External guest access guide (FDC-compiled)** — Sharing modes: Only members / Anyone with a link / upcoming direct app invite. Contributor permissions and invite timing still pending Amichay; viewer/guest claims C002/C003 remain unverified.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13532787417)
- **#ask-vibe-ai Q&A (grade D)** — Growth (25 apps) granted only via CPQ with VP RevOps approval; no verified way to set a 3-month term. Code cannot be edited directly (paste snippets into chat). Runtime credits: AI actions ~4 credits, emails/API integrations 1 credit per run/call, board read/write and exports free. No verified answer for Connect Boards linking to sub-items. Vibe paid with AI credits for Enterprise since 4 Nov (#cco-enablement-updates).
  Source: Slack #ask-vibe-ai, #cco-enablement-updates (2026-11-10 to 11-16)

## 2026-10-19 to 2026-10-26

Board/Slack digests (grade C/D, unverified).

- **Full version history — Beta, gradual release (all tiers)** — Unlimited versions with revert, was last 3. Web and mobile.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13382888530)
- **Vibe API calls excluded from the account daily API limit** — Reported released 20 Oct. CONTRADICTS `monday-vibe-builder/references/data-layer.md` (daily limit 25k on Enterprise). Needs an A/B source before that file changes; queued.
  Source: board (https://monday.monday.com/boards/18411697232/pulses/13333623929)
- **Open Q&A with no answer seen** — WCAG/VPAT coverage, custom domain for public apps, viewer role and guest access, credit estimation (chat cannot estimate), `create_timeline_item` blocked from a Vibe app, published vs auto-save.
  Source: Slack #ask-vibe-ai (2026-10-20 to 25)

## 2026-10-12 to 2026-10-19

No new Vibe releases on the board this week. Q&A confirmed in #ask-vibe-ai:

- **Cross-account transfer** — Use the public template link (builder chevron → Create public template link), choose whether to include connected boards. The cross-account copier does not carry Vibe apps. Enterprise has limitations on generating the link.
  Source: Slack #ask-vibe-ai (2026-10-19)
- **Enterprise permissions** — "Create or edit Vibe apps" and "Publish vibe apps" are role permissions under Administration → AI governance → AI permissions; non-publishers use Publish → Request to publish. Apps use the viewer's own board permissions, so viewers need access to every connected board.
  Source: Slack #ask-vibe-ai (2026-10-15/18)
- **External APIs** — API-key auth only (no OAuth), 1 credit per call, BYOM via API integration. No way yet to restrict who can connect external APIs per user; Vibe team is discussing integration permissions.
  Source: Slack #ask-vibe-ai (2026-10-15/16)
- **Performance on large boards** — Cache board data in local storage, use aggregation API, ask Vibe (Opus, effort "max") to optimize slow actions. If all apps are slow, suspect platform.
  Source: Slack #ask-vibe-ai (2026-10-16/17)
- **⚠️ Bug:** Builder lost /src/generated folders while the live version works — route via DoW; user should not prompt or restore versions meanwhile.
  Source: Slack #ask-vibe-ai (2026-10-16)
- **Unconfirmed:** Vibe app as subitem view (flagged to Amichay Even Chen); Vibe trial extensions go through Business Lounge.
  Source: Slack #ask-vibe-ai (2026-10-16)

## 2026-09-21 to 2026-09-28

- **ENT-readiness — unconfirmed signal** — Internal stakeholder (Gal Amid Hahn) referenced Vibe becoming "ENT ready" as "big news to make our deals happen" (Sep 22, #ask-vibe-ai). No specific feature announced. Watch the channel for follow-up. Also noted: Amichay Even Chen said a data issue was removed temporarily (Sep 25) with a fix not expected before end of year.
  Source: Slack #ask-vibe-ai (Sep 22–25)
- **Scrolling bug in split-screen layout (active)** — Split screen (timeline top / list bottom) has a scrolling issue where the cut-off at initial load doesn't update when scrolling from the top pane. No fix confirmed as of Sep 28. If a client hits this, raise in #ask-vibe-ai.
  Source: Slack #ask-vibe-ai (Sophie Morgan, Sep 28)

## Catch-up, added manually 2026-09-24

Releases weekly-pulse hadn't logged, confirmed via Company Brain and the support
best-practices article on 2026-09-24.

- **Vibe DB** (Full release, all Vibe tiers per the Aug 2026 Product Updates deck) —
  per-app database, ~10 GB / ~1M items, 256 KB per record, no images, no
  automations/dashboards on the data, no draft/live split. Left-pane apps created
  from ~26 Aug 2026 only. Enable via `+` → Integrations → Advanced → "Create fast
  database", or ask "use Vibe DB to store the data".
  Source: Company Brain (Aug 2026 Product Updates deck, #ask-vibe-ai)
- **Up to 20 connected boards** — the support article now states "You can connect
  up to twenty boards at a time". Internal packaging still lists 5 by default and 20
  on Vibe Growth or Custom/Enterprise; confirm per account.
  Source: Docs (https://support.monday.com/hc/en-us/articles/34101891654034, modified 2026-09-22); Company Brain (packaging SOT monday.monday.com/docs/18411930424)
- **Unique page URLs** (since June 2026) — every page can have its own URL with
  working back/forward. Extra query parameters are not reliably forwarded into the
  app on private apps; put record keys in the route path or use item views.
  Source: Company Brain (#ask-vibe-ai, June 2026); confirmed in production on WHSmith, 2026-09-23
- **Board editing from the chat, element selection tool, image generation,
  chat images as app assets** — all listed in the current best-practices article.
  Source: Docs (https://support.monday.com/hc/en-us/articles/34101891654034)

## 2026-09-17 to 2026-09-24

- **Vibe "Request to publish" approval flow — live** — Admins can lock Vibe
  publishing to admins-only. Builders click Publish → admin gets a notification
  → one-click Approve or Decline. Closes the Enterprise governance gap:
  "who controls what goes org-wide in Vibe?" now has an answer.
  (Slack-only this week — not yet logged on IC board.)
  Source: Slack #ask-vibe-ai (https://monday.slack.com/archives/C094ZQJJ8GH/p1788850810482369)
- **Performance issue flagged — multi-page app navigation** — Multiple ICs
  reporting slowness when navigating between pages in a Vibe app. No fix
  announced yet; flag as a known friction point for multi-page builds.
  Source: Slack #ask-vibe-ai (https://monday.slack.com/archives/C094ZQJJ8GH)
- **Vibe webinar on YouTube** — 45 min covering security/permissions model,
  sharing outside accounts, live builds, and common IC questions.
  Source: https://www.youtube.com/watch?v=XeuHr8HmA7E

## 2026-09-14 to 2026-09-21

- **Vibe Stop Button — fully released, all tiers** — Interrupt AI generation
  mid-build, adjust prompt, restart. Saves credits and reduces friction in demos
  and live client build sessions.
  Source: monday board (https://monday.monday.com/boards/8084368131/pulses/13080566422)
- **Vibe Memory — full release confirmed, all tiers** — Previously gradual/
  targeted; now confirmed 100% across all tiers. Apps remember preferences,
  styles, and design choices across sessions.
  Source: monday board (https://monday.monday.com/boards/8084368131/pulses/12851077762)
- **Vibe AI Image Generation — 100% global rollout** — All regions (US/EU/AU/IL)
  at 100%. Vibe apps generate AI images on the fly from board data. ~<10 credits
  each. Powered by gemini-3.1-flash-lite-image.
  Source: Slack (https://monday.slack.com/archives/C095817BPM5/p1789371907318219)
- **Vibe duplicate + replace boards — fully released, all tiers** — Clone a Vibe
  app to another board with the same structure; replace the underlying board
  connection. IC time-saver for templated builds across clients.
  Source: monday board (https://monday.monday.com/boards/8084368131/pulses/12832609226)
- **Vibe apps → external APIs — confirmed fully released, all tiers** — Sep 20
  board re-confirms global release. Framing: "full integration hubs" not just
  dashboards. Any REST API, any external service.
  Source: monday board (https://monday.monday.com/boards/8084368131/pulses/12928960931)
- **Vibe board editing subagent — full release confirmed** — Sep 17 board
  confirms full release status across all tiers.
  Source: monday board (https://monday.monday.com/boards/8084368131/pulses/12832106502)

**Slack signals this week (unconfirmed — verify before telling clients):**
- Multiple ICs asked in #ask-vibe-ai whether Vibe apps can still be published
  publicly (no-login access). No confirmed answer in-thread — verify current
  public publishing status before promising it to clients.
- Vibe add-on pricing confirmed in channel: 10 apps = $100/mo, 25 apps =
  $250/mo. Enterprise 50+ seats cannot purchase the 10-app bucket (25-app
  minimum). AI credits add-on no longer grants free published app slots.

## 2026-08-31 to 2026-09-07

- **Vibe password protection for public apps — now live, not just "coming
  soon"** (Released, gradual rollout to demo accounts). Board logged it Sep 6
  as roadmap; a Sep 7 Slack post from the Vibe team confirmed it already
  shipped. One shared password per app (not per-user — per-user login planned
  later this year at additional cost), Growth tier only (25+ published apps),
  new left-pane apps only (existing apps/board views not yet supported).
  Sessions last 15 minutes. Kills the "who else can see this" objection on
  client demos. Source: Slack (https://monday.slack.com/archives/C094ZQJJ8GH/p1788764413056649)
- **Vibe app building now consumes AI credits** (Released) — each build
  prompt costs credits depending on model chosen; drafting is no longer free.
  The 25-app package only covers publishing quota, not build-time AI usage.
  Real cost-model shift — factor into Vibe scoping and Enterprise budget
  conversations, not just the publish quota.
  Source: monday board (https://monday.monday.com/boards/18411697232/pulses/12984613164)
- **Vibe Multiple Editors** (coming in 1-2 weeks per Vibe team, still
  unshipped) — currently only the app owner/creator can edit; adding someone
  as "owner" does not grant edit access yet. Set expectations accordingly
  until this lands.
  Source: Slack (https://monday.slack.com/archives/C094ZQJJ8GH/p1788192942962699)

## 2026-08-24 to 2026-08-31

- **Vibe apps can connect to any external API** (Released, all tiers) — API
  token auth (GET/POST/PUT), pull data from Jira/Salesforce/Snowflake/etc.
  alongside board data. Also enables Bring-Your-Own-Model (Gemini, Claude,
  OpenAI) for the app's AI logic. 1 credit per API call. No OAuth support yet.
  Source: Slack (https://monday.slack.com/archives/C094ZQJJ8GH/p1787823804802649)
- **Vibe AI Plan Mode** (rolling out, monday.monday now) — toggle "Plan" in
  the prompt box; Vibe proposes app options, features, theme/design
  direction, and a visual flowchart before building. Good opener for scoping
  conversations with clients who aren't sure what to build.
  Source: Docs (https://monday.monday.com/docs/18397954182)
- **Vibe Memory** (gradual release, full release targeted Aug 2026) — apps
  can now remember context/state across sessions instead of resetting each
  time. Reduces repetitive setup for client-facing apps.
  Source: monday board (https://monday.monday.com/boards/8084368131/pulses/12851077762)
- **Vibe Sketch Your App** (fully released) — draw or upload a sketch/
  wireframe/screenshot and Vibe generates a working app from it. Useful live
  in discovery calls.
  Source: monday board (https://monday.monday.com/boards/8084368131/pulses/12801273355)
- **Vibe Board Editing Subagent** (fully released) — Vibe can now edit
  *existing* boards (columns, views, automations) via natural language, not
  just generate new ones from scratch.
  Source: monday board (https://monday.monday.com/boards/8084368131/pulses/12832106502)

**Open questions flagged in Slack this week (unconfirmed, worth checking
before telling a client either way):** whether public Vibe apps require
viewers to log into *some* monday account on mobile even when meant to be
fully public; whether Contributor-level board permissions block item
creation inside a Vibe app the way they do natively; pricing flexibility
below the 25-app package minimum. None of these were resolved in-thread —
verify current behavior before committing to an answer.
