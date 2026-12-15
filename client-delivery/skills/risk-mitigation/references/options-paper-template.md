# Client closing template (Options Paper / Recommendation document)

Merges the two official templates on board 8762867000: the Design Options Paper
(deck) and the Recommendation Document ("Project Assessment Summary", Google Doc).
Both share one spine; the deck adds options with pros and cons. Client-safe.

## Spine

1. **Title:** monday.com & [Customer] Options Paper (or Project Assessment Summary).
   Add the date.
2. **Overview:**
   - Client, assessment dates, conducted by.
   - Who the customer is and the use case.
   - Why PS was involved, when and by whom.
   - Main stakeholders.
   - Time frame and hours spent.
   - Purpose of the document: a summary of the assessment, the core challenges, the
     current configuration and its complexity, recommendations and next steps.
3. **Current status (customer point of view):**
   - Use case type and details: number of boards, how they connect, number of users.
   - What is working well: what they are happy with.
   - What is not working well: the complaints.
   - How it is affecting them today: the consequences.
4. **monday team findings:** what the IC/SA found in the configuration, framed as
   root causes in the setup. Back each finding with a measured number.
5. **Options and recommendations:** one or more options. For each option give pros,
   cons and considerations, with account numbers (for example, 60 connected boards;
   the limit is 200; migration is manual). Mark the recommended option. Then write
   each recommendation in four parts: Today, What to do, What this gives you, Who
   does it.
6. **Next steps and costs:** owner, action and timing. If monday.com can offer
   support, name the agreed paid package and its hours (PoC 30 h, API consultation
   10/20/30 h, CT package, implementation 60/90 h, or Managed Services) as a
   proposal; the choice is the client's. If it cannot (product limit, no product fit,
   process change needed), say so plainly; the Deal Commitment route stays internal.
7. **Close:** thank you, an invitation for questions, and the meeting tool for
   follow-ups.

## Proven additions (from the ALDI Platform Review, Dec 2026)

Use these when the case is large enough to need them:
- **What stays the same:** list the end-user work that is untouched, to protect adoption.
- **Today vs target data flow:** a diagram of how data moves now and after the change.
- **Ownership table:** which board is in charge of each field.
- **Capacity budget:** for example workflow slots or API calls, if limits drive the design.
- **Checks before build:** what must be verified in the live account, and why.
- **Decisions the client must make:** a numbered list.
- **Gated future product:** listed with readiness checks and no dates.

## Guardrails

- Plain language; no internal IDs, tickets or tracker references.
- No pricing, renewal, risk-board or commercial-owner language.
- No unconfirmed product dates.
- Follow the client's own follow-up email for owners and timing where one exists.
