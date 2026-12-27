---
name: handover-brief
description: "Turn the sales handover into an internal brief: promises, pain points, red flags, budget, open questions. Use for 'what did sales promise', 'parse the sales handover', or a newly sold project."
---

# Handover Brief (task)

> **Before you start:** follow "Before every delivery task" in `../PROJECT-STRUCTURE.md`
> (run `refresh-check`; never judge build progress from a stale demo workspace).


Turn everything known from the sales process into one structured internal brief.
Read `PROJECT-STRUCTURE.md` for how to resolve the project and where things live.

## Resolve & read
1. Resolve the project (ask which if ambiguous). Read its `meta.json` → SKU
   `meta.json` (note `engagement_type`) → client `meta.json`.
2. Read sales-stage calls from client `All Calls/`, filtered to this project (or
   untagged client-level sales calls) and to `project`/`mixed` relevance — treat
   `commercial`/`internal` as background. Deepen a pivotal call with
   `pull-gong-transcripts` only if exact commitments matter.
3. Read `Client Context/account-overview.md` and anything in the project `inputs/`
   (CRM export, email threads, opportunity summary — read binaries via the Drive
   connector).

## Write `deliverables/handover-brief.md` (internal)
1. **Client snapshot** — company, industry, size, key contacts and roles.
2. **Promises made by sales** — committed, implied, or demoed; cite the call/email.
3. **Pain points** — what they need to fix, in their words.
4. **Red flags** — unrealistic expectations, scope ambiguity, political dynamics.
5. **Budget & timeline signals.**
6. **Open questions** — what sales didn't answer, to raise at kickoff.

Be direct; flag conflicts between promises and what's realistic. Internal only.

## After
Short chat summary leading with red flags and open questions. Never invent promises
or contacts — unknowns become open questions.
