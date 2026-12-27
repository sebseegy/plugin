# Vibe facts that the Vibe skills share

One home for the facts that used to differ between `monday-vibe`, `monday-vibe-builder`,
`vibe-board-builder` and `vibe-prompt-injection`. If another file disagrees, this one wins.
Grades: A = tool schema or seen live, B = official docs or Vibe team post, C/D = unverified.
Last checked: 2026-12-15 (two-weekly audit).

| Topic | Current fact | Grade, source |
|---|---|---|
| Viewer seats | Can't open apps that show board data, except on the Vibe Growth package, which includes viewer access | B, support 28451758349842 (modified 19 Nov 2026) + Vibe team 30 Nov |
| Boards per app | Starter 5, Growth 20. Plan for 5 until the package is confirmed | B, owner post 30 Nov 2026 |
| Build prompt credits | Flash ~10-20, Sonnet ~30-50, Opus ~50-500. Seen in real builds: 35-454 per prompt | B, support 36207944364434 (modified 2 Dec 2026) |
| Failed prompts | Not documented. Credits were used on failed runs at Wren and WHSmith: budget as charged, promise nothing | D, own builds |
| In-app AI actions | ~4 credits per AI call (Vibe FAQ, Nov 2026); older sources say 8 per run or per file. Give clients a range | conflict |
| Background work | Apps run only while open. "Vibe Automations" is rolling out in the coming weeks, beta on request with the account's BB id. Until confirmed on the account, use monday automations or workflows | B, Vibe team 13 Dec 2026, no support article |
| External users | Announced, not live: ~600 credits per user per month, auth beta expected mid-Dec 2026, SSO and data scoping early Q1 2027 | B, Vibe team 9 Dec 2026 |
| Code access | Read with `vibe_get`, save with `vibe_edit_code`; owners and editors only | A + B, 15 Dec 2026 |

## Board and column IDs in prompts

Connect the boards first, always. IDs in a prompt never replace connecting them.

- **Build through the MCP (`vibe_create`):** pass boards in `board_ids`. Keep IDs and schemas
  out of the prompt text.
- **Prompt that Basti pastes:** connect the boards in the Boards panel, then list the exact
  board and column IDs as a column map, so Vibe doesn't match columns by title.
- **App that will be duplicated, transferred or made public:** keep IDs in the one column-map
  module only. IDs spread through prompts or components break re-pointing.
- Never paste a loose list of IDs. Vibe has read one as instructions and queried every board.
