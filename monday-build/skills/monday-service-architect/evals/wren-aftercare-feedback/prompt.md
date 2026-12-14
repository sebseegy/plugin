---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, WebFetch, WebSearch]
---

I need a solution scope + proposed setup for Wren Kitchens on monday Service (aftercare). Context: Wren bought 20 Service seats alongside WM and CRM. Aftercare inbox is a shared Outlook inbox; issues come from house builders, mostly as notification emails from builder portals (Clixifix, Taylor Wimpey, Cala) in different formats: new nominations, updates, appointment reminders that list several plots, thank-yous. Clixifix nominations sometimes only have the details in a PDF inside the portal. Wren must update the builders' portals contractually. One case per defect per plot; plots have a 2-year warranty and live on ~26 operational boards, then move to KAI North/South archive boards 30 days after plot complete. Matt said on 1 Dec the contract is 24h acknowledgement and 28 days to close; my earlier scope email said 24h / 7 days. Team will be max 6 advisors. Remedials go into an existing WM remedial process; CFIM only involved if a visit is needed. ~100 open cases on an old manual aftercare board.

I built a v1 and Becky sent this feedback today:
- Test WAI-00011 didn't log against the existing case, it created WAI-00020 (we had forwarded the sample emails one by one into the test inbox)
- When replying, can we amend the subject line to add the case number?
- One case involves house builder, homeowner, fitters, manufacturers — we could only see the ability to raise one email on the case?
- How would emails be allocated to advisors?
- Can it find the original plot number?
- Incoming emails should not be a separate view, just change the label in the advisor's view.

Write it as a markdown document I can share with them, plus internal notes for me. Save the doc as proposal.md and internal notes as internal-notes.md. Don't contact anyone or change anything in monday.
