# Proposed patches for monday-vibe/SKILL.md (awaiting approval; NOT applied)
Evidence date 2026-10-19. Grades per sources.md.

## P1 - Credits row (SKILL.md ~L161) [claims C004, C006, C041]
Old: `Every build prompt charges, depending on complexity and the chosen model; in-app AI actions ~8 credits per run; failed prompts still charge`
New: `Every build prompt consumes credits by model (Flash 10-20, Sonnet 30-50, Opus 50-500; cost shown at the end of each run). In-app file extraction costs 8 credits per file. Whether failed prompts charge is not documented - check the credit display after a failed run before telling a client.`
Evidence: B - support 32833842348178 (ranges, display); C - Guru CX article (8 credits per file extraction). Absence of failed-prompt statement confirmed in 2 support articles.

## P2 - Permissions row (~L160) [C002]
Old: `Viewer seats can't open vibe apps.`
New: `Viewer seats can't open vibe apps that display board information (even with board access); members and guests can, with access to the connected boards.`
Evidence: B - support 28451758349842.

## P3 - Import row (~L158) [C011] - no change needed (verified, B).

## Do NOT change yet
- Board limit (C007): two B sources disagree (5 vs 20). Resolve via article modified dates or owner first.
- External APIs (C032): a support article still says "not yet"; owner posts/board say released. Resolve before touching text.

## Status 2026-11-30
P1 and P2 are superseded: the Credits and Permissions rows were rewritten directly on Basti's instruction (v1.6.4) using the Nov 2026 Vibe FAQ, with both sides of each conflict stated. See changelog 2026-11-16 to 2026-11-30 and claims C002, C006, C041.

## 2026-12-01 - new patch (awaiting approval; NOT applied)

### P4 - "No background jobs" row (SKILL.md ~L157) [C070]
Old: `| No background jobs | Apps run only while someone has them open; board-triggered work belongs in monday automations |`
New: `| Background jobs (limited rollout) | By default apps run only while someone has them open. Background apps (scheduled reports, Gmail/Outlook sends with nobody in the app) are rolling out to first customers from 29 Nov 2026 and are enabled per account on request via #ask-vibe-ai - not GA, credit cost not published. Until it is confirmed on the account, keep board-triggered and scheduled work in monday automations/workflows |`
Evidence: B - Niv Yahav (Vibe PM) https://monday.slack.com/archives/C094ZQJJ8GH/p1795944378523359 ; Or Ron https://monday.slack.com/archives/C094ZQJJ8GH/p1796024261903739. One owner team, no support article: the limitation is softened, not reversed.

### No patch needed
- Connected boards row (C007): now verified B (owner post 30 Nov: Starter 5 / Growth 20); current wording already matches.
- Permissions row (C002, C067): integrations toggle confirmed by owner (Administration > AI governance > AI permissions > monday Vibe > "Allow integrations in Vibe apps"); vendor restriction and viewer access still conflicted - keep both-sides wording.

## 2026-12-11 - new patch (awaiting approval; NOT applied)
### P-ext - "Sharing" / limits table: external users [C074]
Add: `External users (no monday seat, ~600 credits/user/month): announced; authentication beta expected mid-Dec 2026, data scoping and SSO early Q1 2027 (Or Ron, 9 Dec, grade B). Until live, login-based portals need guests invited to the app and all its boards.`
Evidence: B - https://monday.slack.com/archives/C094ZQJJ8GH/p1796853095058609

## 2026-12-11 - APPLIED
P-ext applied to SKILL.md on Basti's approval (chat, 2026-12-11). P8 applied with a test-first caveat because it rests on one A source.

## 2026-12-15 - new patches (awaiting approval; NOT applied)

### P5 - Permissions row, viewer sentence (SKILL.md L161) [C002]
Old: `Viewer seats: sources conflict — the support article says viewers can't open vibe apps that show board data; the Vibe FAQ (Nov 2026) says viewers can open apps read-only on the Growth package. Confirm on the account before promising either.`
New: `Viewer seats can't open vibe apps that show board data, except on the Vibe Growth package, which includes viewer access (support article, modified 19 Nov 2026; Vibe team 30 Nov).`
Evidence: B + B - support.monday.com/hc/en-us/articles/28451758349842 ("Viewer access is included on the Vibe Growth package."); Or Ron https://monday.slack.com/archives/C094ZQJJ8GH/p1796037574454799.
The same sentence appears in monday-vibe-builder/SKILL.md L106-107 and L111-113; change all three together.

### P6 - Credits row, Opus range (SKILL.md L162) [C041]
Old: `Opus ~200–600 (support article still says 50–500)`
New: `Opus ~50–500 (support article, modified 2 Dec 2026; the Nov Vibe FAQ said ~200–600)`
Evidence: B - support.monday.com/hc/en-us/articles/36207944364434.

### P4b - refresh of P4 wording (SKILL.md L157) [C070]
In P4's new text, name the feature "Vibe Automations" and replace "rolling out to first customers from 29 Nov 2026" with "rolling out to customers in the coming weeks (Or Ron, 13 Dec 2026); beta access on request with the account's BB id". Still one team, no support article: soften, do not reverse.
Evidence: B - https://monday.slack.com/archives/C094ZQJJ8GH/p1797148309001059

## 2026-12-26 - APPLIED
P4 (with the P4b wording), P5, P6 applied on Basti's approval (chat, 2026-12-26). The shared facts now live in monday-vibe/references/vibe-facts.md; update that file first.
