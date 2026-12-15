---
name: monday-build-help
description: "Navigator for the monday-build plugin: given what Basti wants to build, fix or decide on monday.com, names the ONE skill to run next, why, and what to bring. Use when he says 'which skill', 'where do I start', 'what should I use for this', 'help me pick', or describes a build task without naming a skill. Never runs a skill itself. For where a client PROJECT stands and the next delivery step, use client-delivery:services-help instead."
---

# monday-build: which skill, when

Point to one skill. Give the reason in one line and what to have ready. Do not run it.
If two fit, name the first one to run and say when the second takes over.

## 1. Decide what to build

| Situation | Skill |
|---|---|
| Client asks "how do I do X in monday?" and you need a researched answer | `monday-solution-architect` |
| You need the board structure designed (and built via MCP) | `monday-solution-architecture` |
| monday Service: ticketing, shared inboxes, SLAs, portal, a Service scope/proposal or client feedback on a Service build | `monday-service-architect` |
| monday CRM: sales pipeline, leads/contacts/accounts/deals, a CRM setup proposal or build, a CRM migration, or fixing an existing CRM | `monday-crm-architect` |
| "Should this be AI at all, and which AI feature?" | `monday-ai-advisor` |
| You want AI use-case ideas for a specific client | `monday-ai-suggester` |
| AI is in scope as a package: tier, discovery questions, objections | `aitp-advisor` |
| You need workstreams, phasing and an effort estimate | `monday-scoping` |
| Will it hold at this volume? Limits, scale risks | `monday-scaling-watch` |
| Client wants multi-level subitems / a deep WBS: do they need it, and what's the alternative? | `monday-mls-advisor` |

## 2. Build it

| What | Skill |
|---|---|
| Formula column | `monday-formulas` |
| Automation or workflow logic, standard blocks | `monday-workflow-architect` |
| Workflow with webhook, Code, HTTP, MCP, JSON or loops | `monday-workflow-specialist` |
| An AI agent | `monday-agents` |
| A Sidekick instruction prompt | `monday-sidekick` |
| AI columns or AI automation actions | `monday-ai-columns` |
| A whole workspace from one prompt (monday magic) | `monday-magic-prompt-architect` |
| Client account without AI or MCP: staged GraphQL to copy a build in | `monday-build-replicator` |
| Work in a live client account through the Developer Center | `monday-dev-center` |
| Any code or script | `karpathy-guidelines` first |

## 3. Vibe apps

| Situation | Skill |
|---|---|
| Not sure which design step is next | `vibe-design` |
| Simple app, you will paste the prompt yourself | `monday-vibe` |
| Claude should build it through the monday MCP | `monday-vibe-builder` |
| Multi-board app with roles, or it goes to a client | `vibe-board-builder` |
| App exists and needs a change or a fix | `vibe-prompt-injection` |
| Before the first prompt: look, brand, what each screen answers | `vibe-design-direction` (optional: `vibe-design-explore` for 3 variants of one screen) |
| Core screens work, it looks generic | `vibe-screen-review` |
| Motion feels wrong or missing | `vibe-motion-pass` (`vibe-motion-words` to name an effect) |
| Used on phones | `vibe-mobile-pass` |
| Before UAT: worst-case data | `vibe-break-test` |

Usual order for a client app: `vibe-design-direction` → `vibe-board-builder` or
`monday-vibe-builder` → `vibe-screen-review` → `vibe-motion-pass` →
`vibe-mobile-pass` → `vibe-break-test` → `client-delivery:uat`.

## 4. Document and stay current

| Situation | Skill |
|---|---|
| Client-facing build documentation and process diagrams | `monday-build-docs` |
| "What shipped recently?" | `monday-ai-changelog` |
| Are the skills still true? Run the two-weekly claim audit | `weekly-pulse` |

## Not here

Client lifecycle (kickoff, discovery, UAT, go/no-go, closure, call prep, status) is
`client-delivery`; start with `client-delivery:services-help`. Your own weekly
updates and 1:1 prep are `internal-pm:weekly-client-review`.
