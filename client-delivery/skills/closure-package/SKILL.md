---
name: closure-package
description: "Close a paid project: client closure report, internal retrospective, CS handover brief. Use for 'close the project', 'wrap up the project'. Free risk packages → risk-mitigation; reusable learnings → solution-card."
---

# Closure Package (task)

> **Before you start:** follow "Before every delivery task" in `../PROJECT-STRUCTURE.md`
> (run `refresh-check`; never judge build progress from a stale demo workspace).


Produce the closure package from the project's full history. Read
`PROJECT-STRUCTURE.md` for project resolution and paths.

## Inputs
The project's `deliverables/` (handover brief, process map, architecture spec, UAT
triage, go/no-go, hypercare reports), its `docs/`, and relevant client `All Calls/`.
Read binaries via the Drive connector; don't assume a mount listing is complete.

## Outputs — three documents
**`deliverables/client-closure-report.md`:** what was built vs original goals,
milestones/dates, training & adoption summary, recommended follow-on work.
**Client-safe HARD RULE** — exclude internal-only/commercial content.
**`deliverables/internal-delivery-summary.md`:** scope changes (grew/dropped),
hours/timeline vs plan if data exists, risks that materialized + handling, what to
do differently.
**`deliverables/cs-handover-brief.md`:** relationship context (who to talk to/avoid,
sensitive topics), known risks/watch items, expansion opportunities.

## After
Lead with scope changes and expansion opportunities. For polished client build docs,
delegate to `monday-build-docs`. Distinguish documented facts from inference; if
timeline/hours data doesn't exist, say so rather than estimating.
