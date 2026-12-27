# Proposed patches for monday-vibe-builder/SKILL.md (awaiting approval; NOT applied)
Evidence date 2026-10-19.

## P1 - Credit estimate (~L148) [C005, C041]
Old: `Failed prompts are free; stopped prompts are charged up to the stop.`
New: `Failed prompts: not documented - verify via the credit display on a real failed run; stopped prompts are charged up to the stop (unverified, Slack only).`
Evidence: B - no support article states "failed prompts are free". Model ranges (Flash 10-20, Sonnet 30-50, Opus 50-500) match support 32833842348178 - keep.

## P2 - Access model (~L106) [C002, C003]
Old: `Viewers cannot open Vibe apps at all today (read-only for Growth expected ~end Oct 2026, unconfirmed).`
New: `Viewers cannot open Vibe apps that display board information (support 28451758349842). A planned read-only viewer option is not documented in support; treat as unconfirmed.` (Claim expires 2026-10-31 anyway.)

## P3 - Public apps (~L100) [C014, C038]
Add: `Public apps need the Growth package, the board owner to publish, and the admin permission "Publish Vibe apps to the public web" (off by default; only ENT admins can enable). Board views and dashboard widgets are not supported; only apps created after the permission was enabled.`
Evidence: B - support 37168858812306.

## P4 - Agents can manage Vibe apps [C039] - NEW capability to mention in Phase 0/handover
`monday agents and external agents can read Vibe app data, create/update/delete items, ask read-only questions and manage publications (all plans).` Evidence: B - support 37230283024530.

## Do NOT change yet
- Board limit text "5 on 10-app, 20 on Growth" (C007): unresolved conflict between support articles; internal packaging SOT supports the current wording.

## 2026-12-01 - new patches (awaiting approval; NOT applied)
Evidence: A - monday MCP tool list read 2026-12-01 (snapshots/monday-mcp-tools.txt). Tools not exercised on a real app; test on a throwaway app first (queue 38).

### P5 - Duplicate for another client / board set (~L266) [C072]
Old: `- **Duplicate for another client / board set** → UI only (Duplicate → connect new ...`
New: `- **Duplicate for another client / board set** → vibe_duplicate(app_id, name, workspace_id, replacement_board_ids) behind the same approval gate as vibe_create; fall back to the UI (Duplicate → connect new boards) if the call fails.`

### P6 - Editors (~L255) [C072, C033]
Old: `Ownership transfer to the client and adding client editors happen in the UI.`
New: `Ownership transfer to the client happens in the UI. Client editors can be added with vibe_collaborators(action add, role EDITOR, user_id) after approval, or in the UI.`

### P7 - Frontmatter tool list (L3)
Add `vibe_duplicate, vibe_collaborators, vibe_delete` to the listed tools. vibe_delete stays behind an explicit approval gate (irreversible).

## 2026-12-11 - new patch (awaiting approval; NOT applied)
Evidence: A - monday MCP tool schema read 2026-12-11 (vibe_edit_code, vibe_answer). One source; test on a throwaway app first (queue 40).

### P8 - "prompt-only" framing (L9-12) [C013]
Old: `The MCP gives you full lifecycle control, but it is **prompt-only**: ... You cannot read or edit code, and you cannot see the rendered app.`
New: `The MCP gives you full lifecycle control. Builds go through prompts (vibe_create / vibe_update, answer builder questions with vibe_answer), and you can also read the code (vibe_get with include.base_hash) and save hand-written edits under src/generated/ with vibe_edit_code (lint, typecheck and security review run before build; a rejected save changes nothing). You cannot see the rendered app.`
Keep a rule: prefer prompts for features, vibe_edit_code for small exact fixes the builder keeps getting wrong.

### P9 - Frontmatter tool list (L3)
Add `vibe_edit_code, vibe_answer`. vibe_edit_code behind the same approval gate as vibe_update.

## 2026-12-11 - APPLIED
P8 and P9 applied to SKILL.md on Basti's approval (chat, 2026-12-11). P8 applied with a test-first caveat because it rests on one A source.

## 2026-12-26 - APPLIED
P3, P4, P5, P6, P7, plus the viewer sentence from monday-vibe P5 applied on Basti's approval (chat, 2026-12-26). P1 and P2 were already superseded. vibe_duplicate and vibe_collaborators are still untested on a real app (queue 38).
