---
name: uat
description: "Two modes for UAT. Script mode builds a non-technical UAT test script from the architecture spec and process map. Triage mode categorizes UAT feedback into bug / scope creep / training gap / nice-to-have / blocker with a prioritized fix list and effort estimates. Use when the user says 'UAT script', 'test script', 'triage UAT feedback', 'categorize the UAT results'. Files outputs into the project's deliverables/ folder."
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
