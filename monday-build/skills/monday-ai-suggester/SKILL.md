---
name: monday-ai-suggester
description: Suggests how monday.com AI features (Agents, Sidekick, Vibe, AI-powered automations) could solve a specific client's workflow problems. Use this skill whenever the consultant says "AI ideas", "AI use cases", "AI suggestions", "how can AI help here", "map AI to this", "AI angle on this case", or any variation about applying monday AI to a client situation. Also auto-trigger when the consultant runs monday-discovery AND mentions "we'll use AI for this case" (or similar) — append AI suggestions to the discovery output. Always pulls live AI release info from Slack, the monday AI tracking boards, and the ICs Product Updates board before suggesting, so recommendations reflect the latest features. Light by default: one table of ideas, deeper only on request.
---

# monday-ai-suggester

Take a client's situation (call transcript, discovery map, or summary of what they want) and suggest how monday.com's AI features could solve their problems.

Suggestions must reflect what's shipping now, so check fresh sources first. Keep that check
narrow: look up the features this client could use, not everything that shipped.

## Step 1: Get the client context

Basti will provide one of:
- **Pasted transcript or summary** — work with what he gave you.
- **Discovery map output** — chained from `monday-discovery`, just take the previous output as input.
- **Reference to a Notetaker meeting** — fetch it with `get_meetings_content(ids: [uuid], include_summary: true, include_topics: true)` on the monday.monday connector (same flow as `monday-discovery`); find ids with `explore_meetings(query, access: ALL)`.

If he just said "AI ideas" without context, ask which client or call he means.

List the client's pain points and, for each, the one or two AI features that could fit. That
short list decides what you look up next.

## Step 2: Check the current state of those features

1. **Baseline:** read `references/changelog.md` (confirmed releases, fed by `weekly-pulse`).
2. **Slack:** follow the "AI feature research" mode in `references/slack-channels.md`. Short
   searches per candidate feature, last 30 days. Open a thread only when it could change a
   suggestion.
3. **Release boards:** search by feature name with `get_board_items_page`; don't page through
   whole boards. Start with **18411697232** ("Product Updates"; AI items have
   `dropdown_mm32k9yh` set), then **8084368131** (AI release tracker). Use **183946105** and
   **9970212055** only if the first two don't settle it.

For each candidate, note status (in development, beta, GA), limits and the source. Stop once
every candidate has a status or is marked unconfirmed. If a source fails or is empty, say so
and carry on.

## Step 3: Cross-reference client situation with AI capabilities

For each pain point or workflow in the client context, ask: **"Which current monday AI feature could touch this?"**

Don't force matches. If a pain point doesn't map cleanly to anything AI does well today, say so honestly. Basti would rather hear "AI doesn't fit here yet, flag for later" than a stretched suggestion that wastes a client's time.

The four buckets to consider:
- **Agents** — autonomous task-doers triggered by board events, schedules, or other agents. Good for: routing, triage, multi-step workflows that used to need a human.
- **Sidekick** — in-context AI helper inside boards/items. Good for: drafting updates, summarizing threads, suggesting next steps, answering questions about board data.
- **Vibe** — AI-driven generation of boards, apps, or workflows from natural language. Good for: rapid prototyping, getting clients started without a heavy build.
- **AI in automations / formulas** — AI-powered building blocks inside existing automation recipes. Good for: classification, sentiment, summarization, extraction inside flows the client already has.

(Update these descriptions from what you found in Step 2.)

## Step 4: Output

One table, best idea first. Every pain point gets a row, including those with no fit.

```
# AI suggestions — [client]

| Pain point | Idea | Feature | Status (source, date) | Confidence |
|---|---|---|---|---|
| [from the call] | [one line] | Agent / Sidekick / Vibe / AI in automations | GA / beta / unconfirmed | High / medium / low |
| [from the call] | No good AI fit yet: [why] | — | — | — |

**Start with:** [the one idea to do first, and why]
**Not checked or failed:** [sources, if any]
```

## Step 5: Go deeper only when asked

- **"Go deeper" / "what would this look like":** add the boards, columns and automations needed.
- **"Build plan":** a rough plan another consultant could pick up, with board structure, column
  types, triggers and agent prompts.

## Chaining with monday-discovery

If Basti ran `monday-discovery` in the same conversation **and** said something like "we'll use AI for this case", "let's add AI ideas", "AI angle on this", or similar — automatically run this skill against the discovery map output. Append the AI suggestions section to the existing discovery doc; don't replace it.

If he didn't mention AI, don't chain. Discovery-mapper standalone is the default.

## Style

- Simple literal English. No corporate fluff ("circle back", "synergy", "leverage", "unlock value", etc.).
- Bold for emphasis, bullets and clear headers for scannability.
- If a Slack/board pull returned nothing useful for a topic, say so plainly: "Couldn't find recent updates on [X], working from baseline knowledge."
- Never invent features. If unsure whether a capability exists, flag it: "Worth checking — I think there's a Sidekick option for this but couldn't confirm in today's pull."
- If a pain point genuinely doesn't fit any AI feature, say so: "AI doesn't have a clean angle here yet."
- Numbers and units stay as plain text — no LaTeX.
