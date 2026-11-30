# Board update format (friday mode)

Derived from the most consistent updates on the team's board. A generic template
failed a held-out check (2 of 4), so copy this format exactly.

```
DD/MM Update:
Summary:
• Status in one line
• What changed with the client / decision made
• Hours: X of Y h (source)
Next steps:
• High-level milestone (owner, date)
• …
Risks:            <- only if there is one
• …
```

## Rules (each came from a correction)

1. Next steps are high-level milestones for the reader of the board, not task lists.
2. Use the `•` bullet character, not `-`. Posting converts these lines to a list.
3. Never @mention anyone.
4. Summary is three bullets: status, client change or decision, hours.
5. Check this week's events before writing "before X".
6. No placeholders such as `[CONFIRM]`. Every number comes from the board or Salesforce.
7. Draft only.

## Posting (only after approval)

`create_update(itemId, body)` with the body as HTML (`<p>` for the header lines,
`<ul><li>` for bullets). No mentions list.
