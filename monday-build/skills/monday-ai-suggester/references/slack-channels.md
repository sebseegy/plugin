# Slack channel reference (single source of truth)

Shared by `monday-ai-suggester` and `monday-discovery` (build-ideas mode). When the
channel list changes, update this file only.

> These channel names are a starting baseline drawn from team usage. Verify they
> exist in the current Slack workspace; if a channel errors or is renamed, note it
> in "Sources pulled" and continue — never block the whole run on one channel.

## How to search

Slack search treats spaces as AND and has no OR. Use one short query per feature, scoped to a
channel, last 30 days: `Sidekick in:#cco-enablement-updates after:YYYY-MM-DD`. Read the few
results that matter, and open a thread only when it could change the answer. Don't read whole
channels.

## Tier 1 — AI feature channels (search first)

These carry the highest-signal AI release news:

- `#cco-enablement-updates` — official enablement announcements (releases, betas, limit changes)
- `#ask-ai-workflows` — AI workflow blocks and capabilities
- `#ask-ai-agents` — agents / digital workforce
- `#ask-vibe-ai` — monday vibe

## Tier 2 — product channels (search only if the feature touches them)

- `#ask-boards`, `#ask-dashboards-widgets`, `#ask-work-management`,
  `#ask-monday-db`, `#ask-projects`

## Tier 3 — IC / team channels (search for build inspiration)

- `#emea-services`, and your regional services / IC channels

## Modes

- **AI feature research** (monday-ai-suggester): search Tier 1 per candidate feature, then
  Tier 2/3 only for what's still open. Look for announcements (🎉, "now live", "GA", "beta"), new
  capabilities, plan-tier info, limitations other consultants flagged, and use
  cases others built. Skip user troubleshooting unless it reveals a feature/limit.
- **General build inspiration** (monday-discovery build-ideas): search Tier 3 +
  relevant product channels for comparable client builds; cite the channel and
  person only if actually found — never fabricate.

Run channel queries in parallel where possible. If a pull fails or is empty, record
it in "Sources pulled" and proceed with what you have.
