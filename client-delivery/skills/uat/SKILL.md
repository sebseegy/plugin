---
name: uat
description: "UAT for a client build: write the non-technical test script, or sort feedback into bug, scope creep, training gap, blocker. Use for 'UAT script', 'triage UAT feedback'. Stress-testing a Vibe app → vibe-break-test."
---

# UAT — Script & Triage (task)

> **Before you start:** follow "Before every delivery task" in `../PROJECT-STRUCTURE.md`
> (run `refresh-check`; never judge build progress from a stale demo workspace).


One task, two modes. Pick from the request; ask if ambiguous. Read
`PROJECT-STRUCTURE.md` for project resolution and paths.

## Inputs
- `deliverables/architecture-spec.md` (primary for script mode),
  `deliverables/process-map.md`, project `inputs/feedback-notes/` (for triage).
- If the architecture spec is missing, suggest running `solution-build` first.

## Script mode → `deliverables/uat-test-script.md`
Per scenario: name + which workflow it covers, who runs it (role/persona),
step-by-step instructions for a **non-technical** user, expected outcome, pass/fail
criteria, edge cases.

## Triage mode → `deliverables/uat-triage.md`
Categorize every feedback item as **Bug · Scope creep · Training gap · Nice-to-have
· Blocker**; prioritized fix list with rough effort and owners.

## After
Triage: lead with blockers and scope-creep (the decisions needing a human). Don't
invent feedback; keep test steps genuinely non-technical.
