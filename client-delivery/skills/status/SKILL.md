---
name: status
description: "Where one client project stands: done, open, risks. Use for 'where are we', 'project status', 'progress update', 'health check'. All projects for Friday or a 1:1 → weekly-client-review; what to run next → services-help."
---

# Project Status (task)

> **Before you start:** follow "Before every delivery task" in `../PROJECT-STRUCTURE.md`
> (run `refresh-check`; never judge build progress from a stale demo workspace).


Give a grounded current-state read of a project. Read `PROJECT-STRUCTURE.md` for how
to resolve the project and where things live. This is a read — don't change files
unless asked.

## What to read
1. Resolve the project (ask which if the client has several). Read project →
   SKU (note `engagement_type`) → client `meta.json`.
2. The project's `deliverables/` — whatever exists (handover brief, process map,
   architecture spec, UAT triage, go/no-go, hypercare reports, closure docs). Their
   presence tells you what's been done.
3. The `All Calls/call-inventory` Sheet filtered to this project — recent activity
   and `key_next_steps`. Open individual call files only as needed; summary level is
   usually enough.
4. `Client Context/account-overview.md` for account facts.

## Produce
A concise status: engagement (client, SKU, project, type), where things stand (2–4
sentences), what's been delivered (from the files present), open items / next steps
(from open-questions, UAT blockers, call next-steps), and any risks. Ground every
statement in what you read; if something's unknown because a file is absent, say so.

If the folder isn't a recognizable project, say so and point to `/project-setup`
(client) and the relevant task skills. If context looks stale (old
`last_context_sync`), note it and suggest `/update-context`.

## Output
Present in chat. Save to `deliverables/status-YYYY-MM-DD.md` only if asked.
