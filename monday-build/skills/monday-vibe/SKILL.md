---
name: monday-vibe
description: "Design and prompt monday vibe apps — monday.com's AI-powered no-code app builder at monday.com/vibe. Use whenever the user wants to build an app on monday vibe, mentions 'monday vibe', asks to create a custom app or view inside monday.com, wants to turn a workflow into an app, says 'vibe coding' or 'generate a vibe prompt', or describes a work problem and is a monday user (they may not know vibe exists). Interviews the user, then outputs a ready-to-paste vibe prompt. monday vibe changes fast and the team accumulates internal know-how, so this skill ALWAYS checks current vibe docs on support.monday.com AND searches Slack for internal recommendations before advising — never from memory alone. This is NOT the Vibe Design System (React) or the monday apps developer MCP. If the monday MCP Vibe tools are connected and Claude should build the app itself, use monday-vibe-builder instead."
---

# monday vibe App Design & Prompting

**monday vibe** (monday.com/vibe) is monday.com's no-code AI app builder. Describe
what you want in plain language and it generates a working app — data schema, UI,
workflows, permissions — inside monday.com, no code. This is NOT the Vibe Design
System (React components) or the monday apps MCP (developer tooling).

Your job: interview the user, ground yourself in current docs + internal knowledge,
then output a ready-to-paste vibe prompt.

**Quick baseline first:** skim `references/changelog.md` — a dated log of confirmed
vibe releases fed automatically by `weekly-pulse` each week. It's a fast starting
point, not a replacement for the live check below on anything stakes-sensitive.

## Ground yourself before advising — always check docs AND Slack

vibe is fast-moving, and the team's best practices live as much in Slack as in the
docs. Before giving specific guidance, prompts, or claiming what vibe can/can't do,
do both and fold what you find in:

1. **Latest vibe docs.** Run `site:support.monday.com vibe <topic>` (and check
   monday.com/vibe). Confirm current capabilities, limits, supported patterns, and
   stated best practices rather than assuming — the static guidance below may lag
   the product. If a page is a JS-rendered shell, retry to read snippets or open
   with browser tools. Surface sources as links.
   The FAQ/troubleshooting article is often blocked by a bot check when fetched
   automatically — use Company Brain (below) to reach it.
2. **Slack for internal recommendations.** Search for working prompt patterns,
   gotchas, performance tricks, things to avoid (terms: "vibe", "monday vibe",
   "vibe app", plus the app domain). Prefer recent messages and people who own/use
   vibe. Cite the threads you relied on.
3. **Company Brain** (`company-brain-agent`, poll with `check-status`) answers from the
   CS knowledge base, CX Genie, Sales knowledge and #ask-vibe-ai in one query —
   the fastest way to get limits, packaging and pricing with sources. Ask it to cite
   sources and dates, and treat anything it marks uncertain as unconfirmed.

When internal advice and docs conflict, surface both and note the tension. If
something isn't documented and no one's covered it, say so rather than inventing.

## The interview

Collect everything the conversation, the client files and the board already answer. Then ask for
what's missing in **one message**, as a short numbered list (or the question tool, if there is
one). Skip the message if nothing important is missing.

- **Never assume, always ask:** the problem it solves, who uses it (including anyone without a
  monday seat), and which existing boards it writes to.
- **Everything else:** pick a sensible default and carry on.
- **After the answers, deliver.** Put an `Assumptions` list above the output, one line each, so
  Basti can correct them in one reply. Ask a second time only if an answer contradicts another
  or leaves one of the "never assume" points open.

1. **The problem** — what task or pain are you solving? (describe what's broken/slow
   today, not the app yet)
2. **The users** — who uses it (you, team, roles)? What must they be able to do?
3. **The data** — what information must it work with? (fields, categories, statuses,
   dates, names, numbers)
4. **The structure** — what should it show? Dashboard? Form? Table? Timeline?
   Charts? **Any wireframe/screenshot to base layout on? Share it now.**
5. **The actions** — what can users do? (create, update, submit, filter, approve,
   export)
6. **Existing boards** — does it connect to monday boards/data already set up?
7. **Constraints** — must-haves, must-nots, specific fields, permissions?
8. **Visual reference** — brand colors or a screenshot/website/app to match? Share now.
9. **Device** — mostly desktop or mobile?

Good defaults: desktop first; the client's brand colors, or the industry standard for the app
type if there's no brand (never the generic default look). If an answer is vague ("track
things", "like a dashboard"), write down the reading you chose as an assumption. Ask for a
wireframe or screenshot in the same message if layout matters.

## Output: the vibe prompt

The `Assumptions` list first, then a single clean **foundation prompt** to paste into the vibe
builder chat. monday's
official guidance is to cover four things: **what** you're building, **who** it's for,
the **tasks** it performs, and how it should **look and feel** — there's no length
limit. For a simple standalone app, aim for under ~350 words, start with "Build me an
app that…", plain language, omit empty sections. Save to plain `.txt` if saving to
file (minimal formatting — no `===`/`---`/`***` separators).

Pick the right path first:
- **Scope still fuzzy?** Tell the user to turn on **Plan mode** (the "Plan" toggle in
  the prompt box): vibe proposes features, a design direction and a flowchart before
  building. The first prompt may cost more credits but saves iterations.
- **App reads/writes several monday boards, has roles, or goes to a client?** Use
  the `vibe-board-builder` skill — it designs the boards and writes a longer,
  ID-based build prompt.
- **App already exists and needs changes or fixes?** Use `vibe-prompt-injection`.

```
Build me an app that [core purpose].

Users: [who uses it and what they need to do]

Data fields: [key fields/columns needed]

Views/screens: [what each screen/section shows — if a structural reference was shared, describe the layout it implies]

Actions: [create, update, filter, submit, etc.]

Board connections: [existing monday boards to pull from or write to]

Constraints: [must / must not]

Design: [light/dark/mixed]. Colors: [brand colors or direction]. Typography: [fonts or "clean sans-serif"]. Style: [spacious, editorial, bold headings, rounded buttons…]. Optimized for: [desktop/mobile]. Inspired by: [visual reference — omit if none].
```

## Design & performance best practices (fold in, confirm against docs)

- **Batch API calls** — combine queries; avoid one call per entity.
- **Keep UI simple** — no complex charts or decorative motion. Feedback motion only (press, hover, menus, sheets, ~150–250ms ease-out); no entrance animations on app screens. Details: monday-build:vibe-motion-pass.
- **Server-side calculations** — read pre-calculated values; use the **aggregation
  API** for counts and totals instead of fetching every item.
- **Load only what's needed** — query fewer columns (e.g. just name + status), filter
  by date range, skip items marked done, and **lazy-load** secondary boards only when
  the user opens that tab.
- **Paginate large data** — 50–100 item pages; show initial results fast. Board
  queries cap at ~500 items per call. Don't paginate a list that must be complete for
  a validation or save check.
- **Cache large boards** (1,000+ items) in browser local storage for instant reloads,
  with a staleness window and a visible Refresh — a bad fetch cached in local storage
  is served for the whole window and a browser reload doesn't clear it. Cache may
  paint the screen; it must never approve a save.
- **Timezone safety** — treat dates as noon local time, not midnight, to avoid
  day-shift from UTC conversion.
- **Theme tokens** — use semantic `bg`/`border`/`fg`, not `white`/`gray-800`, so
  light/dark modes work.
- **Optimistic updates only for visual state** (toggles, expand/collapse). For data
  writes, save → re-read → then show success; never claim a save that wasn't verified.
- **Columns by ID** — have vibe resolve board columns by column ID and type, not by
  title; renamed columns otherwise break the app.

## Prompt engineering

vibe responds best to simple clear instructions, **one change at a time** (verify
before continuing), and small steps with checkpoints — don't pack multiple big
changes into one prompt. Structure a prompt around: persona/role, core function,
data entities, workflows (when X → do Y), UI preferences, permissions.

Avoid assuming deep branching logic or complex formulas, that project boards
already exist, or over-engineering the first iteration — get core working, then
refine.

Builder tools worth telling the user about:
- **Element selection tool** — click an element in the editor to reference it in the
  prompt instead of describing where it is (appears on existing apps after one more edit).
- **"undo this"** in the chat reverts the last edit.
- **Auto Update off** after publishing keeps new changes in draft until "Update changes".
- **Prompt queueing** — prompts run in order; only queue prompts that change different
  parts of the app, or they can collide.
- **Upload a sketch, screenshot or CSV/XLSX** (up to 5,000 rows; always creates a new
  board) instead of describing layout or data in words.

## Platform limitations (confirm current numbers against docs)

Facts shared by all Vibe skills: `references/vibe-facts.md`.

| Limitation | Workaround |
|---|---|
| Connected boards | Support docs (Sep 2026): up to 20 at a time. Internal packaging: 5 by default, 20 on Vibe Growth or Custom/Enterprise. Default to Enterprise (never ask the user about plan): plan for 20 only if Vibe Growth or Custom/Enterprise packaging is confirmed for the account, else treat 5 as the ceiling; move app-internal data to Vibe DB |
| Complex conditional logic | Break into simpler rules, iterate |
| External APIs | **API Requests integration** (`+` → Integrations → API Requests): API-token auth only (no OAuth), GET/POST/PUT, token stored securely and never in app code, 1 credit per call (each page counts). Email via the Gmail/Outlook integration |
| Background work (limited rollout) | By default apps run only while someone has them open. "Vibe Automations" (scheduled reports, email sends with nobody in the app) is rolling out to customers in the coming weeks (Or Ron, 13 Dec 2026, grade B); beta access on request with the account's BB id. Not GA, credit cost not published. Until it's confirmed on the account, keep board-triggered and scheduled work in monday automations/workflows |
| External users (no monday seat) | Announced, not live: authentication beta expected mid-Dec 2026, data scoping and SSO early Q1 2027, ~600 credits per user per month (Or Ron, 9 Dec 2026, grade B). Until it ships, a login-based portal needs guests invited to the app **and** all its boards; a public app (Growth) shares one password and shows everyone the same data. |
| Data migration | CSV/XLSX import (5,000 rows, new board), or export/import with careful field alignment |
| Very large or app-internal data | **Vibe DB**: ~10 GB / ~1M items, 256 KB per record, no images, no automations; left-pane apps created from ~26 Aug 2026; no draft/live split (draft testing writes real data) |
| Permissions | Board permissions are the floor — the app can't elevate them. Viewer seats can't open vibe apps that show board data, except on the Vibe Growth package, which includes viewer access (support article, modified 19 Nov 2026; Vibe team 30 Nov). Public apps (Growth, admin toggle) have no per-user access control. **Nov 2026 (board digest, unverified):** public "Anyone with a link" sharing is now plan-gated (100% EU/AU/IL, 50% US as of 15 Nov) — accounts on plans without it can't set it; a board digest said admins can allow/restrict integrations and limit the AI vendor, but the Vibe FAQ (Nov 2026) says restricting models/vendors is "not yet" possible (in development, no ETA) — conflict, do NOT offer it as a governance answer. What the FAQ does confirm: role permissions for "Create or edit Vibe apps" and "Publish vibe apps", zero-retention models hosted in the customer's region, no cap on runtime credits yet. Sharing modes: Only members / Anyone with a link / direct app invite (not yet released; contributor permissions pending confirmation) |
| Credits | Every build prompt charges, depending on complexity and the chosen model; build prompt ranges: Flash ~10–20, Sonnet ~30–50, Opus ~50–500 (support article, modified 2 Dec 2026; the Nov Vibe FAQ said ~200–600 for Opus); in-app AI actions ~4 credits per AI call, not per field (Vibe FAQ; an older CX article said 8 per file extraction); email and API Requests integrations 1 credit per run/call; board reads/writes and file exports are free; failed prompts: behaviour disputed (docs silent), don't promise either way. Enterprise accounts can pay for a Vibe plan with AI credits since 4 Nov 2026 (same price; an active add-on switches only at renewal). Growth (25 apps) is granted only through CPQ with VP RevOps approval |
| Formula complexity | Simple calculations, rely on rollups |

**Sidekick can also build Vibe apps and agents from a plain-language prompt** (board digest, Nov 2026, unverified) — a lower-barrier entry for clients intimidated by the builder; still hand off to this skill for a precise prompt.

## After delivering the prompt

Tell the user: paste it into the vibe builder chat, then refine with follow-ups in
that chat ("add more spacing", "use the accent color for CTAs", "add a status
column"). If they're unsure what vibe is: it's monday's built-in app builder — you
describe what you want and it builds a working app in your workspace, no code.

Standing preferences (brand colors, logo, "always ask before big changes") can go in
**Vibe Memory** — Settings → Memory, or "Remember…" in chat — instead of every prompt.
Memory holds instructions, not data.
