---
name: discovery-synthesis
description: "Combine several discovery calls and notes into one process map plus a gaps list, showing where stakeholders contradict each other. Use for 'process map', 'synthesize discovery'. A single call → monday-discovery."
---

# Discovery Synthesis (task)

> **Before you start:** follow "Before every delivery task" in `../PROJECT-STRUCTURE.md`
> (run `refresh-check`; never judge build progress from a stale demo workspace).


Synthesize everything learned in discovery into a Process Map. Preserve disagreement
rather than average it; separate client-ready content from internal gaps. Read
`PROJECT-STRUCTURE.md` for project resolution and paths.

## Inputs
- Discovery-stage calls from client `All Calls/`, filtered to this project and to
  `project`/`mixed` relevance. **Delegate per-call mapping to `monday-discovery`**
  for any call needing depth (it produces a per-call summary + visual); aggregate
  those into the cross-call map here. When a call defines a workflow/approval/
  integration precisely, deepen it with `pull-gong-transcripts`.
- `deliverables/kickoff-debrief.md` and `deliverables/open-questions.md` if present.
- Project `inputs/` (consultant notes, workshop outputs).

## Outputs
**`deliverables/process-map.md` (client-ready, sections 1–5 shareable):**
1. Current-state workflows (per team, step by step)
2. Pain points per workflow
3. Key stakeholders (owners, blockers, champions)
4. Decision-making logic (approvals, escalation, exceptions)
5. Data & integration needs

**Client-safe HARD RULE:** sections 1–5 draw only from `client-safe`,
project-relevant content; never internal-only/commercial material. Gaps go in the
internal file, not filled from sensitive sources.

**`deliverables/internal-gaps.md` (internal):** open questions and **contradictions
— flag both positions and who said each, never reconcile silently.** Carry forward
unresolved items from `open-questions.md`.

## After
Lead the chat summary with contradictions and the biggest gaps. Never invent
workflow detail — an unknown step is an open question.
