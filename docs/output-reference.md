# Output reference

The default Dataset stores one item per delivered DuckDuckGo organic result.

| Field | Type | Required | Description |
| --- | --- | :---: | --- |
| `type` | string | Yes | Always `organicResult`. |
| `resultId` | string | Yes | Stable query-specific identifier for downstream deduplication. |
| `query` | string | Yes | Search query that produced the result. |
| `queryId` | string | Yes | Identifier derived from the normalized query and search settings. |
| `region` | string | Yes | Regional market used for the search. |
| `safeSearch` | string | Yes | `Strict`, `Moderate` or `Off`. |
| `page` | integer | Yes | Result page from 1 to 10. |
| `pagePosition` | integer | Yes | Organic position within the page. |
| `position` | integer | Yes | Organic position across all fetched pages for the query. |
| `title` | string | Yes | Organic result title. |
| `url` | string | Yes | Decoded destination URL. |
| `domain` | string or null | No | Hostname extracted from the destination URL. |
| `displayUrl` | string or null | No | URL text displayed on the result page. |
| `description` | string or null | No | Visible search-result snippet. |
| `pagesFetched` | integer | Yes | Number of pages fetched for the query. |
| `organicResultsFound` | integer | Yes | Unique results found before any final platform-budget truncation. |
| `paginationStoppedReason` | string | Yes | Reason pagination stopped for the query. |
| `fetchedAt` | string | Yes | ISO 8601 timestamp recorded when the query completed. |

Nullable fields remain explicit `null` values when DuckDuckGo does not provide them. Do not silently convert them to zero in downstream ranking analysis.

## Run summary

The default Key-Value Store contains a `SUMMARY` record with aggregate query, page, result, retry, challenge, delivery and billing counters. It also records the billable event name and whether a graceful stop was requested.

## Query statuses

`QUERY_STATUSES` contains free diagnostics for queries that are empty, failed, partial or skipped because of a spending limit. These records are operational metadata, not Dataset results and not `organic-result` billing events.

Inspect [`../data/sample-output.json`](../data/sample-output.json) for one complete item from a successful published Actor run.
