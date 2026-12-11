# Open questions for owners (newest first)

Rule: an item leaves this queue only when a grade A/B source answers it. Ask via Slack (Basti sends; the audit never posts).

## Seeded 2026-10-19
1. **C004 vs C005 - do failed Vibe prompts charge credits?** Support docs are silent (checked 2026-10-19). Patch proposed to say "not documented". Still ask Amichay Even Chen for the real behaviour, or test one failed run and read the credit display.
2. **C003 - viewer read-only access for Growth, "~end Oct 2026"?** No support doc mentions it. Expires 31 Oct. Ask Amichay Even Chen, else drop the claim (patch P2).
3. **C023 - SharePoint/OneDrive for agents: released or in progress?** Board item says Released, source Release Board card (13210452165) says in progress. Ask Vera Metzner / check the card status.
4. **C028 - Org Agent Directory Enterprise Phase 2 (5 Oct): landed?** Check #ai-agents-product-updates owner post.
5. **C033 - Vibe multiple editors (promised 1-2 weeks on 31 Aug): shipped?**
6. **C026 - Sidekick multi-Gmail send bug: fixed?** (flagged 24 Sep)
7. **C008 - public fullstack apps 403 on server writes: fixed?** (flagged 24 Sep)
8. **C034/C035 - limits.md dated 2026-06-02, sourced from a Guru card.** Re-verify "moves" items against current monday-all/support content.
9. **C022 - Agent Phone: which countries after IL/US?**

## Build-run notes 2026-10-19
- Could not verify any claim in the build run: `web_fetch` refuses URLs not supplied in a user message (give it the verbatim support URLs once, or run the audit with WebSearch), and `read_docs` for Vibe FAQ doc 18397954182 rejected the `ids` argument via this connection. First scheduled run must establish baseline snapshots and retry these.
- All 37 ledger rows start `unverified` on purpose; nothing has been promoted to `verified`.

## Added 2026-10-19 (verification pass)
10. **C007 - boards per Vibe app: 5 or 20?** Support "Get started" (28451758349842) says 5; best-practices (34101891654034) reportedly says 20 (modified 2026-09-22); Guru CX article says both. Need article modified dates or owner answer (Amichay Even Chen).
11. **C032 - Vibe external APIs:** support "FAQs and Troubleshooting" (32833743243282) still says "not yet"; board/Slack say released Aug 2026. Is the support article stale? Need its modified date.
12. **C039 - new:** agents can manage Vibe apps (support 37230283024530). Decide whether monday-agents / vibe-builder should mention it (patch P4).
13. **Method gap:** monday knowledge tools hide article modified dates, so support text can never reach "fresh" status without a pasted URL for web_fetch. Paste the Vibe support URLs from sources.md into chat once so the scheduled run's first fetch is allowed.

## Added 2026-10-26 (weekly run)
14. **Vibe daily API limit: still 25k on Enterprise?** Board (20 Oct, SwissAI briefing, grade C) says Vibe API calls are excluded from the account daily API limit. Contradicts `monday-vibe-builder/references/data-layer.md` line 25. Owner: Vibe team (#ask-vibe-ai). Need an A/B source; do not patch data-layer.md until then.
15. **Entity Retrieval sub-agent: Beta 25% or GA?** Board (25 Oct) says Beta/limited; #ai-agents-product-updates (20 Oct) says GA. Owner: Kangan Malik / agents team.
16. **Standalone Brains: account 5 only or GA?** Board status "Released" vs text "available on account 5". Owner: agents team.
17. **Self-serve credit numbers** (wire 20,000 min net-30; card 500 min; 1.5x; expiry) come from a Slack session (grade D). Need the pricing/support page before quoting to clients.
18. **Proposed patch (not applied):** `monday-workflow-architect/references/limits-and-failure-modes.md` line ~131 says AI credit consumption isn't visible per-workflow; board says per-block visibility released. Needs B source (support article) first.

## Added 2026-11-16 (weekly run, limited)
19. **Run scope:** no schema/MCP/support snapshots taken (baselines still absent); no claim promoted to verified; evals not run (2/15 keyed). Owner: Basti.
20. **Vibe public sharing gate (US 50%)** — confirm 100% and that it matches C014. Owner: Amichay Even Chen.
21. **Shared-agent permission model** (Slack answer, grade D) — need support doc. Owner: agents team.
22. **Vibe external guest access** — contributor permissions + direct app invite timing pending. Owner: Amichay Even Chen.

## Added 2026-11-17 (from bastis-vibe-design decision D3)
23. **Does Vibe offer a source/code download?** `platform-facts.md` L198 says not supported; `vibe-prompt-injection` L67 and `vibe-board-builder` L381 rely on it. Owner: Vibe team (#ask-vibe-ai).
24. **Boards per Vibe app / connected boards:** support article 34101891654034 now says "connect up to five boards at a time"; `platform-facts.md` cites the same article as 20 (see C007, item 10).

## Added 2026-11-30 (Vibe FAQ rerun + pulse 16-23 Nov)
25. **C067 - can admins restrict Vibe integrations or the AI vendor?** Board digest says yes, Vibe FAQ says "not yet". Owner: Niv Yahav / Or Ron (#ask-vibe-ai).
26. **C002 - viewers on Growth: can they open Vibe apps read-only?** FAQ says yes, support article 28451758349842 says no. Owner: Niv Yahav.
27. **C041 - Opus build prompt range: 200-600 (FAQ) or 50-500 (support article)?** Check the article's modified date.
28. **C008 - public app writes:** FAQ says public apps write board data. Test one write on a throwaway public app, then drop the 403 warning.
29. **C068 - `invoke_workflow_expert` removed from the monday MCP.** Test `invoke_workflow_reader` / `invoke_workflow_updater`, then rewrite the build steps in monday-workflow-architect (and one mention in monday-workflow-specialist).
30. **C069 - shared-agent credits charged to the creator:** is there a per-user limit or a workaround? Owner: agents PM (#ask-ai-agents thread p1795430987315729).
31. **"Enterprise can pay for Vibe with AI credits since 4 Nov":** not mentioned in the Vibe FAQ, which says the AI credits add-on no longer grants app slots. Owner: #ask-ai-pricing.

## Added 2026-12-01 (two-weekly run; first baselines)
Resolved this run: items 10 and 24 (C007 - owner post 30 Nov: Starter 5 boards / Growth 20, grade B). Item 19: baselines for MCP tools and GraphQL schema now exist.
32. **C070 - Vibe background apps:** "rolling out to first customers", enabled per account on request (Niv Yahav 29 Nov, Or Ron 30 Nov). Which packages, what does a background run cost in credits, GA date, where is it switched on? Owner: Niv Yahav (#ask-vibe-ai). Patch P4 in proposed/monday-vibe.md waits on your approval.
33. **C071 - workflow roles (Owner/Editor/Viewer):** does ownership transfer remove the "creator is the single point of failure / notifications go to the creator only" behaviour in monday-workflow-architect SKILL.md L217? Read doc monday.monday.com/docs/18441314929 (not read this run). Owner: Ziv Pitshon.
34. **Support articles not reachable (6 of 11):** 32833842348178 (Permissions and Pricing), 32833743243282 (FAQs and Troubleshooting), 37168858812306 (public apps), 37230283024530 (agents manage apps), 33515393103378 (HTTP block), 36885999990930 (external agent) returned a client error to the fetch tool. C038, C051 and the support side of C032/C041 stay unchecked. None of the 5 fetched pages shows a modified date, so freshness is still unproven.
35. **C019 - Standard plan and workflows:** AI Credits article says Standard gets 3 active workflows; "Get started with AI workflows" says Pro and Enterprise only. Owner: Eyal Mutzary / Amir Matalon.
36. **Agent ownership transfer - which tiers?** Changelog 9-16 Nov says admins on all tiers; board 25 Nov (SwissAI scoop, grade C) says rolling out to Enterprise. Owner: agents team (#ai-agents-product-updates).
37. **Eval Q03 answer key looks outdated:** key says viewers cannot open Vibe apps; FAQ and the 30 Nov owner post say Growth includes viewer access. Basti to confirm and re-key (the audit never edits keys).
38. **C072 / C073 - MCP has vibe_duplicate, vibe_collaborators, vibe_rename, vibe_delete.** Try vibe_duplicate with replacement_board_ids on a throwaway app before approving patches P5/P6 in proposed/monday-vibe-builder.md.
39. **Support article 34101891654034 wording:** item 24 recorded "up to five boards at a time"; today's fetch reads "up to twenty boards at a time". One of the two retrievals was wrong or the article changed; no modified date to tell.

## Added 2026-12-11 (manual run requested by Basti: "update all my skills")
Resolved this run: C037 (Manage Views full release, B). C071 re-confirmed with the support article.
40. **C013 - vibe_edit_code is in the monday MCP.** Run one small edit on a throwaway app (vibe_get include.base_hash, then vibe_edit_code) before approving patch P8 in proposed/monday-vibe-builder.md. Also answers item 23 (code access) for read; download still open.
41. **C077 - Pro 150 private boards / 25K quota:** existing ~6K Pro touch accounts at 2027 renewal (CCO enablement) or new customers (Partners Group digest)? Is the 25K merged quota real? Owner: pricing (#ask-ai-pricing / CCO enablement poster).
42. **C078 - Project product on Pro:** fully blocked or new accounts only? Read Release Board card 13556991975.
43. **C079 / C080 - loop blocks and LLM choice:** release status per Release Board cards 13237275538 and the loops card. Owner: Eyal Mutzary / Amir Matalon.
44. **C076 - AI automation credit repricing:** get the per-action numbers from the AI Credits support article (29544502265746) once updated; which ~220 accounts are excluded?
45. **BBC (Enterprise, account 3841444):** user with role "Team Admin NEW" could create agents despite AI permissions excluding the role (#ask-ai-agents 7 Dec). Is role-based agent-creation permission enforced? Owner: Sagi Linshits.
46. **C074 - Vibe external users:** confirm the auth beta date and credit price (600/user/month) once the support article ships.
