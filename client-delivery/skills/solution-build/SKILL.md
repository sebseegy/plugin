---
name: solution-build
description: "Turn a project's process map and handover brief into an architecture spec, then build it after approval. Use for 'architecture spec', 'build the demo', 'now build it' in a client project. One-off board design → monday-solution-architecture."
---

# Solution Build (task, orchestrator)

> **Before you start:** follow "Before every delivery task" in `../PROJECT-STRUCTURE.md`
> (run `refresh-check`; never judge build progress from a stale demo workspace).


Drive the build for a project and file its deliverables. Does NOT re-implement the
build method — **delegates to the craft skills**. Read `PROJECT-STRUCTURE.md` for
project resolution and paths.

## Inputs
- `deliverables/process-map.md` (primary), `deliverables/handover-brief.md`,
  `deliverables/internal-gaps.md`, project `inputs/solution-templates/`.
- If the process map is missing, suggest running `discovery-synthesis` first.

## Delegation
1. **Design → `monday-solution-architecture`** (archetypes, one-board-per-unit,
   topology, connections; it pulls `monday-scaling-watch` for limits and
   `aitp-advisor` when AI is in scope). Capture the written design as
   `deliverables/architecture-spec.md`.
2. **AI features → `monday-ai-advisor`** (routes to `monday-agents`,
   `monday-sidekick`, `monday-ai-columns`, `monday-vibe`); reflect choices in the spec.
3. **Formulas → `monday-formulas`.**
4. **Build it (demo/client workspace) → `monday-solution-architecture` build half**,
   under the approval gate below.
5. **Document → `monday-build-docs`** (writes to `docs/`).

## Approval gate (building in a real/demo workspace)
**Propose first, build second — always.** Lay out the plan, wait for explicit
approval ("go"/"build it"), redraft+re-confirm if edited. Build in dependency order
(folders → boards → columns → groups → connect/mirror → items → values → automations
→ dashboards → forms → docs → views). If something fails, stop, show what was built,
ask — don't guess.

## Outputs
- `deliverables/architecture-spec.md` — the written design.
- `deliverables/monday-api.json` — ready-to-run JSON for the first board (verify
  field shapes against the API first).
- `deliverables/risk-log.md` — anything monday can't natively support + scale risks.
- `docs/…` — build documentation/diagrams via monday-build-docs.

## After
Lead the summary with risks and anything not natively supported. (Engagement type
from the SKU meta matters: managed services may skip the formal launch/closure arc.)
