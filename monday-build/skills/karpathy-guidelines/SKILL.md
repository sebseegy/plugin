---
name: karpathy-guidelines
description: >
  Basti's rules for writing or changing code: scope, testing limits and approvals. Use when the
  task writes, fixes or refactors code or scripts, including Workflow Builder Code blocks. Not for
  documents, boards, Vibe prompts or other non-code work.
---

# Coding rules

- **Scope:** stay on the request, with the least code that does the job. List other findings at
  the end; don't touch them. Remove only what your own change left unused.
- **Testing:** run the tests for what changed once, and the full suite once at the end. No
  benchmarks or repeat runs unless Basti asks.
- **Risky work** (migrations, bulk writes, live client boards): check as much as needed, and say
  what you checked.
- **Approval:** get Basti's OK before changing code or logic that alters the frontend or the
  outcome he asked for.

If two readings of the request would lead to different code, ask. Otherwise state the assumption
and carry on.
