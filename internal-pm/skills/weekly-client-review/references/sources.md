# Sources, rawest first

IDs, table and column names are in `accounts.md` (local). This file holds the method
and the pitfalls.

| Need | Source | How | Pitfall |
|---|---|---|---|
| Salesforce end date | Kremer `run-sql` | `scripts/sf_end_dates.sql` | The date is set automatically from the SKU assignment: treat it as a default, not a decision. It is a copy and lags Salesforce by one sync |
| Same date, no Kremer | PS high-level board | The "Project Expected Closed Date" column | Matches the Salesforce field |
| Hours used / budget | PS board, managed-services items | Board columns | The mirror column returns an empty value via the API, so hours can't be read live. Snapshot them and say so |
| What happened in calls | monday Notetaker | `get_meetings_content` with `include_topics: true` and action items | Summaries alone miss closures and hours detail. Always read the topics |
| Recent events | Slack | `slack_search_public_and_private`, DMs first | At most 20 hits per query: run several queries |
| Client emails | Gmail | `search_threads` then `get_thread` | Large threads: process in a script, don't page them through chat |
| Last board update per item | monday GraphQL | `scripts/last_updates.graphql` | Board-level update queries came back empty; item-level works |
| Office days, 1:1 time | Google Calendar | `list_events` with `eventType: WORKING_LOCATION`; full-text search on the manager's name | Use `startTime` / `endTime` (local, no offset) |
| Manager's expectations | Notetaker, manager 1:1s | `get_meetings_content(search: "<manager>")`, summaries and action items, last 8 calls | Output is large: save to a file and search by meeting header |

If a source is unavailable, say so and name what is missing from the output. Do not
substitute a digested version silently.
