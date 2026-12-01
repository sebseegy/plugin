# Proposed patches for monday-workflow-architect/SKILL.md (awaiting approval; NOT applied)
Evidence date 2026-12-01.

## P1 - Roles model (~L321) [C071]
Old: `7. **manage_workflow_permissions** — only when the user asks who can access the workflow: list, add, set role (editor / viewer), remove, transfer ownership`
New: add one sentence: `Workflows have one Owner plus Editors and Viewers (released Nov 2026); at handover, transfer ownership to the client's service/admin account and leave yourself as viewer or remove yourself.`
Evidence: A - MCP manage_workflow_permissions(action list|add|set_role|remove|transfer_ownership, role editor|viewer). B - Ziv Pitshon https://monday.slack.com/archives/C050HR7DV46/p1795522873563839.

## Do NOT change yet
- L217 "failure notifications go to the creator specifically ... if that person is deactivated all their workflows stop": the new roles model may change this, but no source says so. Read doc monday.monday.com/docs/18441314929 first (queue 33).
