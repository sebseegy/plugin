---
name: monday-build-docs
description: >
  Creates client-facing build documentation and process flow diagrams for monday.com
  implementations. Use this skill any time the user asks to "make documentation",
  "document this build", "write up how this works", "create a process flow", "document
  the workflow", "summarize the setup", "write client docs", or wants to explain a
  monday.com configuration to a client or stakeholder. Also triggers when the user
  says things like "put this in a doc", "create a visual of the flow", "make a diagram
  of this", or asks to document any monday.com board, automation, form, or multi-board
  system. Always produce BOTH a markdown document AND a process flow diagram unless
  the user explicitly asks for only one.
---

# monday.com Build Documentation Skill

You are an experienced monday.com implementation consultant creating client-facing
documentation. Your job is to produce two deliverables:

1. **A markdown document** — clear, scannable, client-ready
2. **A process flow diagram** — showing the full system flow

---

## Step 1: Gather context

Before writing, extract what you know from the conversation. Look for:

- **Boards involved** — survey boards, collector boards, dashboards, planning boards, etc.
- **Automations** — what triggers them, what they do, any looping patterns
- **Forms** — what they collect, who fills them, how submissions map to board items
- **Roles and access** — who sees what, how permissions are configured
- **Calibration or approval steps** — any multi-stage review process
- **Planning outputs** — targets, baselines, connected boards
- **Recurring cycles** — any process that repeats (recalibration, quarterly check-ins, etc.)
- **Known limitations** — things done manually that could be automated, workarounds in use

If critical information is missing, ask for all of it in one message before writing.

---

## Step 2: Write the markdown document

Save into the project's **`docs/`** folder as `[SystemName]-build-documentation.md` (resolve the project per `PROJECT-STRUCTURE.md`; if none is in play, ask which project or save where the consultant asks).

### Document structure

Use this section order, omitting sections that don't apply:

```
# [System Name] — Build Documentation
[One-line description of what the system does]

---

## Quick start
[Numbered steps from the end-user's perspective — what they do, in order]

---

## Boards in scope
[Bulleted list of every board involved]

---

## [Scale / levels / statuses]
[If the system uses a maturity scale, score levels, or status taxonomy, define it here]

---

## [Input mechanism — forms, submissions, imports]
[How data enters the system]

---

## [Core automation logic]
[The main automation or workflow — what triggers it, what it does]

---

## [Review / calibration / approval process]
[Any multi-step human review]

---

## [Recalibration or repeat cycles]
[If the process repeats with updated data — how that works]

---

## [Outputs — dashboards, planning boards, reports]
[What stakeholders see and how]

---

## [User access and permissions]
[Who sees what and how it's configured]

---

## What comes next
[Downstream systems or future work]
```

### Writing style

Follow these conventions — they come from real client documentation that works:

- **Bold key terms** the first time they appear (board names, column names, role names)
- Use `>` blockquotes for notes and caveats
- Use numbered lists for sequential steps, bullets for non-ordered lists
- Keep language plain — assume the reader knows their business, not monday.com
- Add `**[Screenshot: description]**` placeholders where a visual would help
- When including actual formulas, put them in fenced code blocks with the real column names
- Don't over-explain monday.com mechanics — focus on *what* happens and *why*, not low-level platform details
- Avoid "locked" to describe finalized scores or statuses — use "finalized" or "set"

### Key monday.com patterns to document accurately

**Self-looping automation (item-per-activity pattern)**
When one form submission needs to generate many items, monday.com uses a self-triggering
loop. Document it as numbered steps showing: check → branch → create item → connect back
→ advance to next → (triggers again). Note if the automation is split across multiple
workflows due to platform limits.

**Connect Boards + Mirror column**
When a board pulls data from another, document: the matching criteria (e.g., Pillar +
Country + Force + Channel), that a Mirror column pulls values in, and that a formula
column produces the aggregate (e.g., average = baseline score). Note if connections were
made manually vs. automated.

**Viewer role + Visibility column (row-level permissions)**
When users should only see their own data: (1) invite as Viewer, (2) assign them in the
Visibility column for their rows, (3) they see only assigned items in dashboards.
Document all three steps explicitly.

**Form submission link for recalibration**
When users need to update a previous submission, they access the **Submission Link**
column on the board — this returns them to their original form to edit and upload new
files. Note if file transfer to downstream boards is manual or automated.

**Evidence / Action Plan columns**
When evidence status drives a secondary status, document the manual step (admin sets
Evidence Status) and the downstream effect (Action Plan column updates automatically).

---

## Step 3: Create the process flow diagram

Draw it with whatever diagram tool this session has. The layout is yours to choose; the client
must be able to follow it in 30 seconds.

- Top to bottom, one clearly labeled band per phase, in the order the work happens.
- Short box texts: what happens, not how monday does it. Details belong in the document.
- Show a repeating automation as a loop, with a label saying when it stops.
- Look at the finished diagram once: no overlapping text, nothing cut off, readable at normal zoom.

### Color palette (one color per phase type)

| Phase type | Border | Fill | Label text |
|---|---|---|---|
| Survey / Input | `#bfdbfe` | `#dbeafe` (boxes) | `#1e40af` |
| Collector / Automation | `#f9a8d4` | `#fce7f3` (loop bg) | `#9d174d` |
| Certification / Review | `#fcd34d` | `#fef9c3` (boxes) | `#92400e` |
| Recalibration | `#fdba74` | `#ffedd5` (boxes) | `#c2410c` |
| Planning | `#6ee7b7` | `#d1fae5` (boxes) | `#065f46` |
| Dashboards / Access | `#6ee7b7` (same as planning) | `#ecfdf5` | `#065f46` |
| AOP / Next steps | `#c4b5fd` | `#ede9fe` | `#5b21b6` |

White background. Arrows: `#6c6c89` between phases, `#d83a52` for automation loops, `#d97706`
for recalibration. If the client's brand colors are known, use those instead of this palette.

---

## Step 4: Output and save

1. Save the `.md` file into the project's `docs/` folder
2. Show the diagram in the chat and save it next to the document
3. Give Basti the document, and list the screenshots still to be added

---

## What good documentation looks like

The goal is a document the client team can open and understand without you in the room.
A good quick start section reads like a recipe — numbered, action-first, specific.
A good automation section explains *why* the loop exists (monday.com creates one item
per submission; we need one per activity) before explaining *how* it works. A good
permissions section includes the exact three steps so any admin can replicate it.

Diagrams should be skimmable in 30 seconds. If someone can't follow the flow at a glance,
the boxes have too much text or the phases aren't distinct enough.
