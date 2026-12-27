# Proposed patches for monday-workflow-architect/SKILL.md (awaiting approval; NOT applied)
Evidence date 2026-12-01.

## P1 - Roles model (~L321) [C071]
Old: `7. **manage_workflow_permissions** — only when the user asks who can access the workflow: list, add, set role (editor / viewer), remove, transfer ownership`
New: add one sentence: `Workflows have one Owner plus Editors and Viewers (released Nov 2026); at handover, transfer ownership to the client's service/admin account and leave yourself as viewer or remove yourself.`
Evidence: A - MCP manage_workflow_permissions(action list|add|set_role|remove|transfer_ownership, role editor|viewer). B - Ziv Pitshon https://monday.slack.com/archives/C050HR7DV46/p1795522873563839.

## Do NOT change yet
- L217 "failure notifications go to the creator specifically ... if that person is deactivated all their workflows stop": the new roles model may change this, but no source says so. Read doc monday.monday.com/docs/18441314929 first (queue 33).

## 2026-12-15 - new patch (awaiting approval; NOT applied)
Evidence: A - monday MCP tool list read 2026-12-15 (snapshots/monday-mcp-tools.txt). Tool not exercised.

### P2 - invoke_workflow_expert is back (L288-289, L348-350) [C085, C068]
Old (L288): `3. **`invoke_workflow_updater`** — the builder (replaced `invoke_workflow_expert`, which is gone from the MCP as of 2026-11-30).`
New: `3. **`invoke_workflow_updater`** — the builder for a draft. `invoke_workflow_expert` (prompt, workflowObjectId, mode live|draft) reappeared in the MCP on 2026-12-15 and can also answer questions about or change one workflow; keep using the updater for builds until the expert has been tested, and never assume either is present - check the live tool list.`
Old (L348): `- Tool history: `invoke_workflow_expert` (the builder until Nov 2026) and `publish_workflow` are no longer exposed. If either reappears, ...`
New: `- Tool history: `invoke_workflow_expert` was removed on 2026-11-30 and is exposed again since 2026-12-15; `publish_workflow` is still not exposed. The tool set is still moving (expert and reader were flagged as duplicates in a directory review, Dec 2026) - check the live tool list before following these steps.`

## 2026-12-26 - APPLIED
P1, P2 applied on Basti's approval (chat, 2026-12-26).
