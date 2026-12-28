# monday-vibe — confirmed release changelog

Dated log of confirmed Vibe releases, newest entry first, fed automatically by
`weekly-pulse` each time it runs. Treat as *last known good* — this only
covers what weekly-pulse has caught so far, so still confirm anything
stakes-sensitive against support.monday.com and Slack per the main skill
instructions.

## 2026-12-21 to 2026-12-28

Vibe team and CCO enablement posts (B), board digests (C, unverified).

- **Vibe tests your app in a real browser — announced (B)** — Vibe can open the app, click through, fill forms, check screenshots on desktop and mobile size, and fix what it finds. Live for a few weeks already. It may add or update items on real boards while testing, but cannot delete items. Much older apps need "Upgrade to new Vibe version (Beta)". Open debate in the thread (24–28 Dec): whether test runs can fire board automations/workflows on live data and third-party integrations; owner position is that it runs at Vibe's discretion and is not fundamentally new. Treat as unresolved for clients with side-effect-heavy automations.
  Source: Shalom Steinbach, #ask-vibe-ai, 24 Dec 2026 16:32 CET (thread through 28 Dec) https://monday.slack.com/archives/C094ZQJJ8GH/p1798126359968119
- **Vibe time-based automations — gradual release, details now published (B, supersedes "beta on request")** — Describe the automation in the Vibe chat; triggers hourly, daily, weekday or weekly; can read and write boards, use AI, send email via Gmail or Outlook. 1 AI credit per action, charged only for steps that succeed. Board lists it as Beta/limited access, CCO enablement as "new feature".
  Source: #cco-enablement-updates, 22 Dec 2026; board https://monday.monday.com/boards/18411697232/pulses/13860329429
- **Public Vibe apps get contributor permissions on connected boards (B)** — If a board restricts writes to owners, external users/guests of a public app get "not authorized" errors. Explanation from Vibe engineering, not a bug.
  Source: Anton Rubin, #ask-vibe-ai, 24 Dec 2026
- **Bug: deleting a Vibe object from the left pane deletes the app but leaves the entry (B)** — Fix in progress. Restore is script-only, via a DOW ticket; the app returns as a new object in the same workspace, so old links change.
  Source: Moshe Ben Avi, #ask-vibe-ai, 24 Dec 2026

## 2026-12-11 to 2026-12-15

Vibe team posts in #ask-vibe-ai (B), the API schema (A), support articles re-fetched (B, two with a modified date) and board digests (C, unverified).

- **Edit apps from any AI agent — announced (B, confirms the 11 Dec entry)** — Agents connected to the monday MCP (Claude, Cursor, ChatGPT, Copilot) and monday agents can read an app's code and save changes; the app is live about a minute later. Only the app's owners and editors can save; every save is a new version in the app's history, so it can be rolled back; the security review uses a small amount of AI credits.
  Source: Eliyahu Many, #ask-vibe-ai, 15 Dec 2026 10:27 CET
- **Viewer access — conflict closed (B)** — The support article now says both "Viewers cannot view vibe apps that display board information" and "Viewer access is included on the Vibe Growth package." Matches the 30 Nov owner post. SKILL.md still words this as a conflict; patch proposed, not applied.
  Source: https://support.monday.com/hc/en-us/articles/28451758349842 (last modified 19 Nov 2026)
- **Opus build prompts ~50–500 credits (B)** — Support article dated 2 Dec 2026: Flash ~10–20, Sonnet ~30–50, Opus ~50–500, Auto-Select varies; charged per message in Chat and Build mode. Supersedes the FAQ's 200–600; patch proposed.
  Source: https://support.monday.com/hc/en-us/articles/36207944364434 (last modified 2 Dec 2026)
- **Vibe Automations — beta on request (B, limited)** — New name for background apps: builders describe scheduled background tasks in the Vibe chat and they run with nobody in the app. "Rolling out to customers in the coming weeks"; beta access per account on request. Not GA, no support article, credit cost not published.
  Source: Or Ron https://monday.slack.com/archives/C094ZQJJ8GH/p1797148309001059 ; board https://monday.monday.com/boards/18411697232/pulses/13782991733
- **Custom MCP servers with OAuth — in the API schema, not announced (A)** — New types describe connecting a custom MCP server to Vibe with no auth, an API token, or OAuth sign-in with automatic client registration (manual OAuth: "not supported yet"). Contradicts "API-key only, no OAuth" in the 31 Aug and 12 Oct entries at schema level; customer availability unknown.
  Source: GraphQL schema, read 2026-12-15 (VibeCustomMcpAuthMethod, VibeCustomMcpFeatureKind, VibePreparedCustomMcp)
- **External users — no beta announcement yet (A/B)** — The schema now distinguishes internal, external ("an external user invited to the app") and anonymous viewers in app analytics. The authentication beta expected this week has not been announced as of 15 Dec.
  Source: GraphQL schema (VibeAppAnalyticsViewerType); Or Ron 9 Dec https://monday.slack.com/archives/C094ZQJJ8GH/p1796853095058609
- **Form-to-Vibe (C, unverified)** — Turn an existing monday Form into a Vibe app that manages its submissions. Roadmap, timing not confirmed.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13782972674
- **Open questions in #ask-vibe-ai, unanswered (D)** — Direct links to pages inside a board-view app return 404 on reload; apps on office TV dashboards show as a static image; no allowlist for outbound API calls (only the "Allow integrations in Vibe apps" permission); which credits pay for Vibe under the individual/pooled credit model.
  Source: #ask-vibe-ai, 11–15 Dec 2026

## 2026-12-01 to 2026-12-11

Owner posts (B), the monday MCP tool list (A), board digests (C, unverified) and bot answers in #ask-vibe-ai (D, unverified).

- **MCP can now edit app code (A)** — New tools `vibe_edit_code` (search/replace edits, full files and deletes under `src/generated/`; lint, typecheck and a security review run before build and deploy; a rejected save changes nothing) and `vibe_answer` (answer the questions a build is waiting on). `vibe_get` returns the code hash to edit against. Contradicts "MCP cannot read/edit app code" in monday-vibe-builder; patch proposed, not applied. Not exercised on a real app yet.
  Source: monday MCP tool list, read 2026-12-11
- **External users — dates from owner (B)** — Invite people outside the account to an app: authentication beta expected the week of 14 Dec, data scoping and SSO early Q1 2027. Digests put the price at ~600 credits per user per month. Today a login-based portal still needs guests invited to the app and all its boards; public apps share one password and show everyone the same data.
  Source: Or Ron https://monday.slack.com/archives/C094ZQJJ8GH/p1796853095058609 ; https://monday.slack.com/archives/C094ZQJJ8GH/p1796851681466239
- **Notifications to Slack and WhatsApp (C, unverified)** — Scheduled (digests, threshold alerts) and event-driven notifications; subscribers opt in from the bell icon. Board status: Released.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13693985866
- **AI blocks in apps share the AI Workflow credit bucket (C, unverified)** — No separate Vibe AI allocation. Board status: Released, all tiers.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13704295121
- **Background apps — still Beta, first customers (C)** — No change since the 30 Nov owner posts.
  Source: board https://monday.monday.com/boards/18411697232/pulses/13671448197
- **Q&A, unverified (D)** — The Vibe label can be hidden from app settings on Growth (Or Ron); the "Sent by vibe app" email footer was just added and has no off switch yet. Changes an app makes to board data run as the signed-in user and appear in the board activity log; there is no Vibe-specific activity log or app version history. Buying the Vibe add-on with AI credits (10 apps = 10,000 credits/month) failed self-serve for a Pro account; eligibility on Pro is unconfirmed. BAA/PHI coverage and audit-log coverage of Vibe actions: no answer.
  Source: #ask-vibe-ai, 7–10 Dec 2026

## 2026-11-30 to 2026-12-01

Owner posts in #ask-vibe-ai (grade B) and the monday MCP tool list (grade A). Support articles re-fetched where reachable; none shows a modified date.

- **Background apps — rolling out to first customers (B, limited)** — Apps can run in the background with nobody in them: scheduled reports, weekly snapshots, Gmail/Outlook notifications. Enabled per account on request to the Vibe team; not GA, no support article, credit cost not published. This contradicts the "No background jobs" row in SKILL.md and the "Not supported: background or scheduled sync" line below — patch proposed, not applied.
  Source: Niv Yahav https://monday.slack.com/archives/C094ZQJJ8GH/p1795944378523359 ; board https://monday.monday.com/boards/18411697232/pulses/13671448197
- **Packaging confirmed by owner (B)** — Starter $100/month: 10 published apps, 5 connected boards per app. Growth $250/month: 25 apps, 20 boards per app, public apps and viewer access. Credits $0.01 each; showing and updating board data is free. Resolves the 5-vs-20 question (C007). Viewer access: the support article still says viewers can't open apps that show board data — conflict stays open (C002).
  Source: Or Ron https://monday.slack.com/archives/C094ZQJJ8GH/p1796037574454799
- **Integrations (B)** — An Outlook send from an app is an integration run, 1 AI credit per run; mail goes from the mailbox connected when the integration was added and can be switched to a shared mailbox. Admins can switch integrations off under Administration → AI governance → AI permissions → monday Vibe ("Allow integrations in Vibe apps"). Restricting the AI vendor is still unconfirmed.
  Source: Or Ron https://monday.slack.com/archives/C094ZQJJ8GH/p1796024261903739
- **External users — announced, not live (B)** — Inviting external users to an app without a monday seat, 600 credits per user per month, "is coming". No date.
- **Correction to the entry below: renaming (A)** — The monday MCP exposes `vibe_rename`, so "renaming an app: not supported" (FAQ) is wrong at least for MCP. The MCP also exposes `vibe_duplicate` (with replacement boards and target workspace), `vibe_collaborators` (add/remove editors) and `vibe_delete`. Not exercised on a real app yet.
  Source: monday MCP tool list, read 2026-12-01
- **Support article check** — "Get started" still says 5 boards and viewers can't open apps; "best practices" says twenty boards and 5,000 import rows. Four other Vibe articles could not be fetched this run.

## 2026-11-16 to 2026-11-30

Vibe FAQ rerun (owner-maintained doc, single source — treat as unverified until a second source agrees) plus board/Slack digests (grade C/D).
Source for FAQ items: Vibe FAQ doc https://monday.monday.com/docs/18397954182 (pasted by Basti 2026-11-24).

- **Conflicts with earlier toolkit text (skills now flag both sides)** — (1) Admins can NOT restrict AI models/vendors yet ("in development, no committed ETA"); the 9–16 Nov board digest said they could. (2) Viewers CAN open apps read-only on Growth; the support article says viewers can't. (3) Opus build prompts ~200–600 credits (was 50–500); Opus now runs a newer model, rolling out. (4) Runtime AI ~4 credits per AI call, not per field; the "8 per file extraction" figure is from an older CX article. (5) Public apps read and write board data — the Sep 403 write bug is probably fixed, not confirmed.
- **Free apps with AI credits ended 18 June 2026** — Accounts that got free apps before then (e.g. 5 on Enterprise, 3 on Pro) keep them until renewal, then apps revert to draft (never deleted). Slack (Amichay, 23 Nov): up to 5 published at once, swappable by unpublish/publish. A customer saw "0/5" next to "Contact Sales" and a July quote of $2,766 — explain it as a legacy entitlement, not a new one.
  Source: FAQ; Slack #ask-vibe-ai https://monday.slack.com/archives/C094ZQJJ8GH/p1795427426428989
- **Packaging** — Buckets 10/25/50/100; 10 apps $100/mo, 25 apps $250/mo; Enterprise 50+ seats must start at 25; free-tier accounts can't build. 10-app package: 5 boards, no public apps, no viewers. Growth: 20 boards, public apps, viewers. Limit can't be raised per account; Growth trial via CPQ at up to 100% discount with VP RevOps approval.
- **Board limit 20 → 50** — FAQ: planned Q4 2026; board digest: "by end of November". Portfolio drill-down: "later" (FAQ) / "Q1" (board). Do not promise a date.
  Source: FAQ; board https://monday.monday.com/boards/18411697232/pulses/13579691531
- **Grandfathered accounts** — Bought Vibe before 6 May 2026: now on the credits model for building, with ~25K extra credits a month as compensation.
- **Trial** — 14 days for touch accounts (admin starts in product), 7 days for no-touch or via Big Brain. Unlimited publishing during trial; apps revert to draft if not bought. Trial includes no AI credits. Extensions via Business Lounge; a trial can't be paused.
- **Admin tooling** — Credits per app and per user (build vs runtime, ~1 day delay) under Administration → AI governance → Vibe apps. "Request to publish" with admin approval (rolling out). Admins can transfer ownership, unpublish or delete any app; they can't view a draft without taking ownership. App quota is account-wide, not per user or team.
- **Collaboration** — Multiple editors rolling out: 1 editor on unpublished apps, up to 400 collaborators on published apps; only the owner can unpublish, delete or transfer.
- **New or clarified capabilities** — Apps can read URL parameters (Oct 2026). Password-protected public apps: one shared password, 15-minute sessions, left-pane apps created since Sep 2026. Multi-level subitems supported; rollup columns on them are not. Vibe has its own API quota, separate from the account's API and automation limits.
- **Not supported** — Capacity Manager data; formulas that depend on mirror columns; renaming an app; offline use; embedding an agent in an app (trigger it through the board instead); background or scheduled sync; converting a board-view app to a left-pane app; Vibe apps inside Template Center templates (known issue). Public template links can't be revoked yet.
- **Service-account writes (workaround)** — API Requests integration with a user's monday token; writes run as that user and board permissions are not enforced for it; 1 credit per call.
- **Compliance** — HIPAA: yes except web search. Guardian DLP covers data written to boards through Vibe.
- **External users** — FAQ: editing by external users planned, extra cost per user, ETA end of 2026. Slack (Or Ron, 22 Nov): leaning early December, email first, SSO next quarter, 600 credits per user. Unverified.
  Source: FAQ; Slack https://monday.slack.com/archives/C094ZQJJ8GH/p1795339485833429
- **Ownership change** — Vibe PM is now Niv Yahav; Or Ron leads the developers. Amichay Even Chen moved to brilliant.ai (internal only, not client-facing).
  Source: board https://monday.monday.com/boards/18411697232/pulses/13579697546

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
