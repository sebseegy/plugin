---
name: weekly-client-review
description: "Turns a week of raw activity across ALL of Basti's client projects into (a) one draft board update per project and (b) a 1:1 agenda plus pre-read for his manager, built from primary sources and checked against the system of record. Two modes: friday (board updates) and one-on-one (manager 1:1 prep). Use when Basti says 'Friday review', 'draft my board updates', 'weekly updates', 'prep my 1:1', 'what do I tell my manager', 'pre-read', or names his manager with '1:1'. Portfolio-wide and weekly: for one project's status in chat use client-delivery:status; for one managed-services account use client-delivery:hypercare-report. Drafts only - never posts an update, never sends a message."
---

# Weekly client review

One job: turn a week of raw activity into one board update per project and a 1:1
agenda for the manager. Everything is drafted from primary sources and checked
against the system of record. Nothing is posted or sent by this skill.

## Modes

| Mode | When | Output |
|---|---|---|
| `friday` | Friday, late morning | One draft update per high-level board item, in the team format; a list of numbers that don't reconcile |
| `one-on-one` | The working day before the 1:1 | Follow-ups, status table with the 4 tests, decisions, hours, feedback check; pre-read text for Basti to paste into Slack himself |

If the mode isn't clear from the request, pick by weekday (Friday = `friday`,
otherwise `one-on-one`) and say which one you picked.

## Steps

1. **Read `references/accounts.md`** (local only, never committed): clients, project
   and board item IDs, manager name, column IDs. If it is missing, copy
   `references/accounts.example.md`, ask Basti for the values once, and stop.
   Confirm the week and the mode in one line.
2. **Pull sources, rawest first**, in the order and with the pitfalls listed in
   `references/sources.md`: Notetaker topics, Slack, email, calendar, boards,
   Salesforce copy.
3. **Run every check below** and collect the failures. These are external checks;
   do not grade your own draft.
4. **`friday`:** draft one update per item in the format in
   `references/update-format.md`. Show all drafts together. Post only the ones Basti
   approves, one approval per post.
5. **`one-on-one`:** build the agenda in `references/one-on-one-agenda.md` and the
   pre-read text. Never send it.
6. **Report in this order:** what could not be verified, check failures, then the
   outputs.

## Checks (all must run)

1. **Dates.** Read the 1:1 day and office days from the calendar, not from the plan.
   Flag any mismatch with what `accounts.md` says.
2. **Hours.** Reconcile every hours figure to the PS board (all SKUs) or the
   managed-services item. List any that don't reconcile. If a figure is a snapshot
   because the live column can't be read, say so next to the number.
3. **Update freshness.** Last update per high-level item via
   `scripts/last_updates.graphql`. Older than 7 days = update needed.
4. **Own hours.** Flag the current week if 0 h is logged by Thursday.
5. **Shared task board.** Compare the manager-shared task board with what is
   actually done. Flag stale "Not Started" items before the 1:1.
6. **Format drift.** Only if the update format is re-derived from other people's
   updates: hold out 30% and require at least 80% match. A failure is the headline.

## Hard rules

- **Drafts only.** Basti posts, or approves each post explicitly. The pre-read is
  text for him to paste.
- **Never @mention anyone** in an update. Editing afterwards does not withdraw the
  notification.
- **No placeholders and no unchecked numbers.** Every number comes from the board or
  Salesforce. If it can't be checked, leave it out and list it as unverified.
- **Check this week's events** (Slack, calendar) before writing "before X".
- **Closure updates:** the account team must be informed without a tag. Ask Basti how
  (default: draft a short separate note to the account manager and the CSM).
- **Privacy.** Client names, item IDs and anything personal or HR-related stay out of
  this skill's committed files. They live in `accounts.md` or nowhere.
