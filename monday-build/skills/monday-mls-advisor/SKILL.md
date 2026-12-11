---
name: monday-mls-advisor
description: Decision advisor for monday.com multi-level subitems (MLS, multi-level boards, nested subitems, sub-subitems, rollup columns). Tells a consultant whether a client really needs MLS, what they gain and lose (automations, dashboards, formulas, mirrors, views, permissions, API, AI, portfolio, scale), and which alternative architecture meets the same underlying goal. Use whenever a client asks for "multi-level subitems", "more than one level of subitems", "subitems of subitems", "a WBS / work breakdown structure", "deeper hierarchy", "rollups from subtasks", or when reviewing / proposing / migrating an MLS board. Also use to draft the client-facing MLS recommendation or proposal. Not for general board design without a hierarchy question (use monday-solution-architecture) or raw limit lookups (use monday-scaling-watch).
---

# monday Multi-Level Subitems (MLS) Advisor

Clients rarely *need* multi-level subitems. They need one of a handful of
outcomes: a deeper work breakdown, numbers and dates that roll up, dependencies at
the task level, or a hierarchy they can see. MLS is one way to get those, and it
has real strengths. It also takes away capabilities that classic boards have
(automation depth, dashboard accuracy, Kanban, forms, scale headroom). Your job is
to **trace each client goal to the option that best satisfies it**, not to
defend or attack the feature.

Snapshot date of the bundled facts: **2026-12-11**. MLS is moving fast: GA
roll-outs, alpha flags and bug fixes land monthly. Treat the references as *last
known good*.

## Reference files (read as needed)

| File | Read when |
|---|---|
| `references/capability-matrix.md` | Always, before you state any limitation. Every cell has a source, a date and a confidence grade. |
| `references/alternatives.md` | Once the client goals are clear, to map each goal to its non-MLS pattern. |
| `references/decision-tree.md` | To produce the verdict: disqualifiers, fit signals, scoring. |
| `references/proposal-template.md` | When the output is a client-facing recommendation. |
| `references/sources.md` | When the user asks "where's that from?", or before you finalise a client deliverable. |
| `references/changelog.md` | To see what changed since the snapshot. Append new findings here. |

## Confidence grades (use them in every answer)

Same A–D scale as the rest of monday-build (`weekly-pulse/references/audit/sources.md`):

- **A**: live truth: GraphQL schema check, monday MCP tool lists, behaviour observed in a sandbox account.
- **B**: official docs (support.monday.com, developer.monday.com, with modified date) or monday staff/product owner, confirmed by reproduction, code reference or an owner post.
- **C**: curated digest (ICs Product Updates board, shipping summaries). Index only; find the B source.
- **D**: a single field report, a bot answer, an IC's list or a community post. Say "reported, unverified".

Never present a C or D as fact to a client. Bugs and roadmap items are **internal-only**
(see the client-safety section below).

## Workflow

### 1. Re-verify the moving parts (skip only for quick internal orientation)
MLS facts age fast. Before any client deliverable, run these checks and log the
deltas in `references/changelog.md`:
- Fetch the support article *Multiple levels of subitems on monday.com* (see
  `sources.md`). Check its "last modified" date against the snapshot, plus the
  limits (750 per parent, 5,000 per board), the unsupported list and the
  automation rules.
- Search Slack: `"multi-level subitems"`, `"multi level subitems"`, `MLS` in
  #ask-boards, #ask-ai-workflows, #ask-projects, #ask-dashboards-widgets,
  #ask-portfolio-devs, #ask-ent-reporting, #multi-levels-of-hierarchy and
  #mls-rollup-formula-support, using `after:` the snapshot date. Look especially
  for: formula/mirror rollup GA, Kanban/forms/required columns, Portfolio at
  Scale + MLS GA (target Feb 2027), managed-template bugs, and the 5,000 cap.
- Optional schema check via the monday MCP: `get_type_details` on `BoardHierarchy`
  (should be `classic|multi_level`) and `CalculatedFunction` (rollup functions).
  If the set gains AVERAGE or a weighting function, the "no average rollup" gap is
  closed.

If a check can't run, say so in the output and drop confidence by one grade on
anything that depends on it.

### 2. Decompose the ask into goals (don't accept "we want MLS")
Ask, or infer from discovery notes, which of these the client is actually after.
Use `references/decision-tree.md` → *Goal inventory*:
G1 deep WBS · G2 rollups (dates, status, numbers) · G3 dependencies/critical path
at task depth · G4 one place to see the whole tree · G5 different entity types per
level · G6 templated project creation · G7 automation at every level · G8
level-specific reporting · G9 level-specific permissions · G10 scale.

Also collect the **sizing facts**: items per project, max children under one
top item, number of concurrent projects, whether the projects sit in a portfolio
(and how many projects per portfolio), plan tier, whether boards already exist
(MLS can't be converted), and which integrations or apps touch the board.

### 3. Run disqualifiers, then fit signals
Use `references/decision-tree.md`. Any **hard disqualifier** ends the MLS route
unless the client explicitly accepts the gap in writing. Then score the fit
signals against the friction signals.

### 4. Map every goal to its best option
Build a **requirements traceability table**: each goal on its own row, with
columns for MLS, classic subitems, multi-board, portfolio + project, and Vibe app
overlay. Mark each cell ✅ native / 🟡 workaround / ❌ not met, and cite the
source of each ✅ and ❌ (matrix row ID, e.g. `AUT-02`). The recommended
architecture is the one that meets the must-haves with the fewest 🟡. It does
not have to be the one with the most ✅.

### 5. Output
Default output (internal advisory, Markdown):
```
## Verdict: MLS recommended / MLS not recommended / MLS with conditions
One paragraph: why, in client language.

## What the client is actually trying to achieve
Goals G# with must-have / nice-to-have.

## Traceability table
Goal × option matrix (✅/🟡/❌ + matrix IDs).

## If MLS: what they gain / what they give up
Gains and losses in priority order, only the ones that matter for THIS client.

## Recommended architecture
Boards, levels, connections, rollup approach. Hand to monday-solution-architecture for the full design.

## Risks & mitigations
Including scale headroom (current items vs the 5,000 cap; growth rate).

## Verification status
Checks run, dates, anything still C/D-grade or unverified.
```
For a client-facing deliverable, use `references/proposal-template.md` and apply
the client-safety rules.

## Client-safety rules (non-negotiable)

- **Internal-only material never goes into client text**: Slack links, DoW and
  bug references, feature-flag names, roadmap targets, alpha status, other client
  names. In the client version, describe a bug-affected behaviour as "currently
  behaves X; we validate before go-live". Never promise roadmap dates.
- Limitations go to clients only at grade A or B. Phrase them as current
  platform behaviour, dated ("as of Dec 2026").
- Present the trade-off fairly. MLS is the right call for some clients (see the
  fit signals). Don't write a proposal that reads as "monday can't do it".
- This skill drafts only. Never send or post anything to a client.

## Hand-offs

- Full board design after the verdict → `monday-solution-architecture`.
- Limit numbers in general (classic boards, connections, PAS) → `monday-scaling-watch`.
- Workflow-builder logic on an MLS board (item vs subitem blocks, Find matching subitem) → `monday-workflow-architect`.
- Formulas over rollup values → `monday-formulas`, but check the formula-rollup status first (matrix `CAL-04`).
- Vibe tree-view overlay as an alternative → `monday-vibe` / `vibe-board-builder`.
- Client proposal formatting → `monday-build-docs`.

## Keep it current

When a fact changes (GA, fix, new limit), update the matching row in
`capability-matrix.md` (value, date, grade, source) and add a dated line to
`changelog.md`. `weekly-pulse` can include this skill in its claim audit.
