# CRM discovery

Start from the PS discovery questionnaire in the CRM implementation Spaces workspace
(see the Enterprise Playbook, SKILL.md "Internal resources"); this list adds what a design needs.

Ask in the client's words; record answers verbatim where they define stages or fields.

## Minimum set (Gate 2)
1. How do you sell? List each motion (new business, upsell, renewal, partner, tender, wholesale). Same steps for all?
2. What is one deal? Do customers buy again? How long is a typical cycle?
3. Where do leads come from (web form, events, inbound email, outbound lists, partners, integrations)? Who qualifies, and what makes a lead qualified?
4. Volumes: new leads per month; contacts; accounts; open deals; years of history to bring over.
5. Team: how many reps, managers, SDRs; territories or segments; how are leads and deals assigned; may reps see each other's deals?
6. Email and calendar: Gmail or Outlook; shared mailboxes; do reps work mostly by phone or WhatsApp?
7. The 3 to 5 numbers leadership asks for every week (pipeline value, win rate, forecast, activity per rep, conversion by source).
8. What happens after a deal is won (onboarding, delivery, invoicing, support) and where does it live today?

## Stage workshop
For each motion: list the stages; for each, the event that moves a deal in and
out, the fields that must be filled at that point, the default close probability,
and what happens automatically (task, notification, hand-off). End with lost reasons.

## Data and migration
- Current system and plan; record counts per object; custom fields in use (export a usage report).
- Duplicates and data quality; unique keys (email, domain, VAT, legacy ID).
- What history matters: open deals only, last 2 years, everything?
- Attachments, notes, emails: needed in monday or archived?

## Integrations
Website forms, marketing tools, ERP/accounting (QuickBooks is native), telephony,
calendar, e-signature, Slack/Teams. For each: direction, trigger, owner.

## Governance
Admins, who may change columns and stages, naming rules, required fields,
data protection (GDPR consent fields, retention).
