---
name: risk-mitigation
description: "Run a monday.com Risk Mitigation Package (EMEA PS policy) end to end: check the request is a Package and not a Consultation or product referral, then produce the three package documents: (1) the Kickoff (Strategic Optimization Workshop agenda + KO deck content), (2) the client closing document (Options Paper / Recommendation document: current status, findings, options with pros and cons, next steps), and (3) the internal closing (PS Projects board update with the account-risk note, Salesforce project summary and SKU item update, marked free of charge). Use whenever Basti says 'risk mitigation', 'RM package', 'risk package', 'strategic optimization workshop', 'options paper', 'recommendation document', 'design options paper', 'close the risk mitigation', 'SF summary for the free audit', or is assigned an at-risk account by the PS Team Lead, even if he only names the client. Files outputs into the project's deliverables/ folder. Not for paid PS closure (closure-package) or a generic kickoff (kickoff)."
---

# Risk Mitigation Package (task)

> **First, run `refresh-check`** (lightweight, automatic): it does a cheap ID-only
> check for new calls and pulls summaries for any genuinely new ones before this
> task reads context. Then proceed.
>
> **Environment guard: before judging any build progress.** Read `build.stage` in
> the project `meta.json`. Risk mitigation work is usually a read-only assessment of
> the client account plus a replica in a demo account. Never call anything "missing"
> because it is not in the demo account; mark client-board facts "unverified, in
> <client> account" unless they came from Kremer, Notetaker or Basti. If
> `build.stage` is missing, ask once where any replica lives and save it.

A Risk Mitigation Package is a **free, time-boxed assessment** for a strategic
account with an open risk. Its product is a clear action plan, not a resolution.
Every document in this skill exists to make that plan credible to the client and
the plan's follow-on (paid PS, Managed Services, product referral) easy for the
account team to own. Keep that frame in mind: most failures of this package come
from scope creep and from promising resolution instead of a plan.

Read `PROJECT-STRUCTURE.md` to resolve the client, SKU and project paths. Read
`references/package-policy.md` once per engagement: it holds the eligibility rules,
roles and hours that every mode relies on.

## Pick the mode

| Mode | When | Output |
|---|---|---|
| 0. Triage | Request just arrived; no SO or KO yet | `deliverables/rm-triage.md` (internal) |
| 1. Kickoff | Package approved, KO call coming | `deliverables/rm-kickoff.md` + KO deck content |
| 2. Client closing | Discovery done, presenting recommendations | `deliverables/rm-options-paper.md` (client-safe) |
| 3. Internal closing | After the closing meeting | `deliverables/rm-internal-closure.md` (internal) |

Pick from the request; ask once if it is ambiguous. Modes run in order, but Basti
often enters mid-way: build from whatever exists (handover brief, calls, earlier
deliverables) rather than insisting on the earlier mode's file.

## Mode 0: Triage (Package or not?)

The policy says about 90% of requests should end as a **Consultation** (up to 3
internal IC sessions with the CSM, IC not client-facing), not a Package. Check the
request against `references/package-policy.md` and state one outcome with the
reason: Consultation, Package, Product referral, or No PS involvement. A risk that
is caused by a hard product limit or missing feature is a product referral (deal commitment process), not a
package: PS delivery would only be a workaround. Walk the process map in the policy
file: eligibility (six criteria, including what Sales promised), then the EM's
"additional assessment required?" criteria. If no assessment is needed, the answer
is a paid package, not a free one. Flag missing data (ARR, employee count, open risk
item, S&P request, sales promises) instead of assuming it.

## Mode 1: Kickoff

Follow `references/kickoff-template.md`. Inputs: the CSM/AM handover (S&P request,
risk item, Slack), Kremer account data, any earlier calls. Tailor every placeholder:

- **Expectations** come from the CSM/AM handover, in the client's words where a call
  has them. If unknown, leave the slide's "Your expectations" open for the client.
- **Timeline** states the hours actually granted on the SO (the template default is
  10 to 15 hours over 3 weeks; ALDI was granted 20). Hours drive everything after.
- **Set the frame early:** this is an assessment that ends in an options paper, the
  actual resolution needs further work. Say it on the deliverables slide in plain
  words; it is the cheapest protection against overrun later.
- Next steps: schedule 2 to 3 discovery sessions, ask for the process map or the
  relevant boards, and request account access or a replica path.

Also draft (internal) the CSM involvement plan from the policy: weekly 15-minute
syncs, the internal recommendation review, the joint closing meeting.

## Mode 2: Client closing (Options Paper / Recommendation document)

Follow `references/options-paper-template.md`. This is the main deliverable and is
**client-safe** (PROJECT-STRUCTURE hard rule): no pricing, renewal or risk-board
language, no internal names of commercial owners, no unconfirmed product dates.

How to make it land:
- **Current status from the customer's point of view** first (use case, what works,
  what does not, how it affects them), then **monday team findings** as root causes
  in the setup, not in the people.
- **Options, not one answer.** Each option gets pros, cons and considerations with
  real numbers from the account (boards, items, load times, limits). Mark the
  recommended option. A product-limited option is named as such and, if a future
  product applies, kept dateless.
- **Recommendations as "what to do"**, one block per recommendation: Today / What to
  do / What this gives you / Who does it. Keep daily end-user work visibly protected.
- **Next steps and costs** name owners and timing from the client's own follow-up
  if one exists. Answer the process map's question "are we able to offer support?":
  if yes, offer the agreed paid package (PoC, API consultation, CT, implementation,
  or Managed Services) with its hours, as a proposal whose choice is the client's;
  if no, state the product limit or no-fit plainly and leave the Deal Commitment
  route to the account team (internal, not in the client document). Hours and
  package names are fine in the client document once the account team agreed them;
  discounts, renewal and risk-board language are not.
- State "nothing was changed in your live account" if the work was done read-only.

Before the client sees it, the policy requires an **internal review with the
account team** (CSM, AM, EM), plus the process map's internal sync with the
requester: list the points they must agree (recommended option, cost estimate for
custom development, which paid package to offer and whether a discount is needed,
or Deal Commitment if support cannot be offered). Draft only; never
send. Offer a polished deck or doc via `presentation-design` or Claude Docs.

## Mode 3: Internal closing

Follow `references/internal-closure-template.md`. Three blocks, one file:
1. **PS Projects (High-Level) board update**: the assessment summary plus the
   playbook's internal note: how this risk affects the account (expansion blocked,
   churn risk, renewal), the account team to mention, the Slack channel link.
2. **Salesforce project summary**: commercials first (free of charge, 100% discount,
   $0), then objective, outcome, deliverables, scope changes, hours, follow-on, risks.
3. **SKU item update**: a short paste-ready block with the same facts.

Hours: report granted vs logged from Salesforce or the PS tracker. If two sources
disagree, show both and ask; never pick one silently. Hours over the grant are
non-billable to the client; say so.

## After every mode

Lead with the decision or risk the reader must act on. Distinguish documented facts
from inference. Never post, send or update Salesforce or monday yourself: these are
drafts for Basti.
