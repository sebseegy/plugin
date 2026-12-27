# monday CRM capabilities, plan gating and limits

Grades per weekly-pulse: A = live/tool schema, B = support article or owner post,
C = digest, D = Q&A. *(moves)* = re-verify before quoting. All dates 2026.
Plans: Basic, Standard, Pro, Ultimate (Ultimate was CRM Enterprise until Oct 2026; B, Dana Aviv #cro-crm-updates 14 Oct).

## Plan table (support 25760992782226, last modified 24 Feb 2026 per fetch summary; read 15 Dec) *(moves)*

| | Basic | Standard | Pro | Ultimate |
|---|---|---|---|---|
| Contacts | 1,000 | 10,000 | Unlimited | (Pro +) |
| Columns per board | 5 | 15 | 75 | Unlimited |
| Custom dashboards | 1 | 5 | 50 | Unlimited |
| Quotes & invoices / month | 20 | 50 | 250 | Unlimited |
| Emails & Activities | no | yes | yes | yes |
| Manage duplicates | no | yes | yes | yes |
| Guests | | 3 free, 4th paid | | |
| Email tracking, mass emails, sequences | no | no | yes | yes |
| Sales forecasting & analytics | no | no | yes | yes |
| Private boards, advanced permissions | no | no | yes | yes + granular board permissions |
| AI lead scoring | no | no | no | yes |
| Automation / integration actions per month | | 250 / 250 | **conflict: 250 or 25,000 on the same page** | page says unlimited; **a CRM Enterprise customer hit a 250k integrations limit (D, #ask-crm 26 Nov)** |
| Sidekick messages per day | | 5 | 5 | 100 |

Open conflicts: Pro action quota (two figures on one page); Quotes & Invoices
reporting article says "Available on Enterprise plan" while the plan page gives
per-plan monthly limits. Confirm both before quoting.

## Feature notes

| Feature | Fact | Grade, source, date |
|---|---|---|
| Entity boards | Core boards and columns can't be deleted or duplicated | B, support 4409464697618 |
| Lead → contact | "Move to contacts" button; item moved by default | B, support 115005311909 |
| Item creation form | When enabled, items can't be created the usual way | B, support 115005311909 |
| Conditional status changes | Required fields when changing a status; Ultimate only | B, support 8675571451282 (16 Aug) |
| Round robin | Rotation resets every 30 days | B, same |
| Account association | Auto-links contacts to accounts; on by default except Ultimate accounts created before Apr 2025; admins change it | B, same |
| Create contacts automatically | Records new contacts when you email them | B, same |
| Shared inbox | Read and write only on Pro or Ultimate | B, same |
| Forecasting view | Maps Stage (status), Deal value (number), Close date (date), Owner (person) | B, support 35252007254930 |
| Targets | Set targets, progress tracks won deals automatically, connects to forecasting; gradual rollout Pro + Ultimate, full release expected by end of 2026 | B, Borahmie Chon #cro-crm-updates 14 Dec *(moves)* |
| Account Hierarchy | Parent/branches with roll-ups; Ultimate only; alpha, GA planned early Q1 2027 | B, #cro-crm-updates 17 Nov *(moves)* |
| WhatsApp | Business number per rep; 1:1 chats only; read-only; matched by Phone column; no history import | B, #cro-crm-updates 1 Dec + support 41299317662866 |
| CRM agents, new home & nav | Agents (Lexi, Alex, Brett, Piper) live for all Ultimate accounts | B, Dana Aviv 14 Oct |
| AI Sales Agent | Voice and SMS outreach; beta, US only; Basic to Ultimate | B, support 31002285812882 *(moves)* |
| CRM mobile app | iOS and Android, Dec 2026 | B, #cro-crm-updates 3 Dec |
| monday campaigns | Still sold and supported; no new feature investment | B, #cro-crm-updates 14 Oct |
| Items per board | 100,000 on CRM Pro (see monday-scaling-watch) | *(moves)* |
| E&A sharing | Per connected mailbox: View only / Read & write (Pro and Enterprise) / Cannot view; applies account-wide | B, mondayall.com/knowledge/qjfp8LM4h7Xn79CeZnKA (copy of support 11870485693202; flagged as possibly outdated in #ask-crm 8 Dec) |
| Manage duplicates | Standard, Pro, Ultimate; values must be identical | B, support 4402803033490 |
| Merge loses E&A | Merging duplicates loses the Emails & Activities timeline; support article says a fix is "coming soon" | D, #ask-crm 1 Dec *(moves)* |
| Account association on upgraded accounts | Accounts upgraded to Ultimate can lack the association flags; Item association menu missing | D, #ask-crm 25 Nov |
| Products & Services entity board | Older CRM accounts may not have it; request via #ask-crm | D, #ask-crm 22 Nov |
| Quotes & Invoices versions | Line items as subitems only on the new Q&I version; older Q&I boards have none | D, #ask-crm 17 Nov |
| Smart Call | Calls recorded, transcribed, summarised to the timeline; 5 AI credits per minute; US numbers; iOS and Android; 5 numbers per account seen as a cap | C, Product Updates board Aug 2026; D, #ask-crm 24 Nov and 9 Dec *(moves)* |
| Revenue Intelligence | Deprecated 2 Oct 2026; use Forecasting view, Targets, dashboards | C, Product Updates board 28 Sep |
| Auto-update CRM | AI enriches and updates records; alpha | C, Product Updates board 26 Oct *(moves)* |
| AI suggestions permissions | Admins control who sees and applies AI suggestions; 100% | C, Product Updates board 18 Oct |
| Meeting Prep Agent ("Brett", Prep Me) | Brief before external meetings; morning email fully released | C, Product Updates board 15 Nov; support 36620705992082 |
| CRM AI agents and credit limits | A Lead Agent (Lexi) kept consuming credits after the account limit was set to 0 | D, #ask-crm-agents 18 Nov: set agent schedules deliberately and watch credits |
| Gmail logging gaps | Gmail "Schedule send" and send-as aliases are not logged to E&A (reported as bugs) | D, #ask-crm 18-19 Nov |
| Mass email tracking | No export of opens/clicks; security scanners inflate clicks | D, #ask-crm 16-17 Nov |
| monday campaigns Shared Contacts | One CRM board per account; no self-service revert | B, support 34012016755602 |
| MCP | Preinstalled on all plans; CRM usable from Claude/ChatGPT | B, #cro-crm-updates 19 Nov |

## Email channels (CRM Specialists doc 18415772612, Jun 2026, B internal) *(moves)*

| | E&A | Sequences | Mass Email | monday campaigns |
|---|---|---|---|---|
| Plan | Standard+ | Pro+ | Pro+ | separate product, Pro & Enterprise |
| Scale | 1:1 | 1:1 automated | small groups | 1:thousands |
| Limits | 2,000 emails/day per connected account | unlimited sequences; 2,000/day per account | "50 at one time, 2,000 per day" (**conflict:** Q1 summary says the 500 bulk-select was restored in Mar 2026) | plan-based monthly limit; 100k/day |
| Sends from | connected mailbox | connected mailbox | connected mailbox | dedicated domain; recipients can't reply |
| In automations | yes | yes | no | no |
| Templates / HTML | templates, no HTML | HTML, no templates | both | both, drag and drop |
| Analytics | no | delivered, open, click | delivered, open, click | open, click, unsubscribe |

## More from the CRM Specialists workspace and Q1 summary
| Feature | Fact | Grade, source |
|---|---|---|
| CRM import | New import experience; groups supported | C, What's new 30 Sep 2026 |
| Manual email association | Re-associate activities to the right item; also Smart Call, Notetaker, calendar meetings; select / deselect all | C, What's new Sep 2026; early granting form exists |
| Gmail/Outlook contact sync | Manual sync into a CRM board at any time, with dedup | C, Q1 summary (Feb 2026) |
| Required fields on mobile | Data validation enforced on mobile too | C, Q1 summary (Mar 2026) |
| Quotes & Invoices v3 | Live template editor; consumption limits by plan with banners and lock | C, Q1 summary |
| CRM automations tab | CRM-specific recipes in the Automation Center | C, Q1 summary |
| Deal insights | Item-level risk score and next best action | C, Q1 summary (Jan 2026) |
| Context layer | "Top Signals" on the homepage | C, What's new Aug 2026 |
| WhatsApp | What's new says "released GA" 1 Dec; Product Updates board says beta | **conflict** (C vs C) |
| Lean implementation package | Offered on the pricing page and help center for self-serve/SMB | C, Q1 summary |
| Free CSM consultation | Yearly Pro+ (20+ seats) and at-risk accounts get free sessions in-product | C, Q1 summary |

## monday MCP (A, tool schemas read 15 Dec)

- `propose-crm-setup`: read-only; runs its own short interview (max 3 questions),
  returns a PROPOSAL with boards, stages and a `setup_token`; refinements:
  rename, remove, add board. Board types: deals, contacts, leads, accounts,
  activities, custom. Up to 4 motions. Returns `CRM_REQUIRED` if CRM isn't on.
- `build-crm-setup`: needs `confirmed: true` after explicit approval in a later
  message; never in the same turn as the proposal; checks name collisions; never
  deletes or overwrites boards; `acknowledge_existing_boards` for populated accounts.
- Scope limits of both: no import from another CRM, no per-assignee privacy, no
  product/regional pipeline splits within one motion, no nested client-of-client
  accounts, no undo, **no saved views, automations or mirror columns**.
- Related tools: `show_connect_integration` (gmail, outlook, googleCalendar,
  outlookCalendar), `check-integration-connection-status`, `create-sequence`
  (always created inactive), `activate-sequence`, `enroll-item-in-sequence`,
  `get-custom-activities`, `create-timeline-item`, `search-crm-recipients`,
  `get-contact-journey`, `get-sequence-analytics`.
