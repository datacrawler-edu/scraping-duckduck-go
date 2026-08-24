# Scraping DuckDuck Go

Scraping DuckDuckGo search results is available through the hosted [DuckDuckGo Search Scraper on Apify](https://apify.com/datascraperes/duckduckgo-search-results-scraper?fpr=edudata) without writing code, or through Python, JavaScript and cURL integrations for automated SERP collection.

[Browse the DuckDuckGo API examples and sample Dataset](https://github.com/datacrawler-edu/scraping-duckduck-go)

This repository contains executable requests, verified sample input, a complete real Dataset item and a reproducible CSV export. It documents the public integration surface without exposing the Actor's private implementation, infrastructure or credentials.

## What this repository helps you do

- Scrape ranked DuckDuckGo organic search results for one query or a keyword list.
- Collect titles, destination URLs, domains, displayed URLs and snippets.
- Localize searches across 68 regional markets and configure Safe Search.
- Request up to 10 result pages and 100 unique organic results per query.
- Export DuckDuckGo SERP data to JSON, CSV, Excel or JSONL for SEO and research workflows.

## Example result

The complete verified item is available in [`data/sample-output.json`](data/sample-output.json), with the same fields in [`data/sample-output.csv`](data/sample-output.csv).

```json
{
  "type": "organicResult",
  "query": "OpenAI",
  "queryId": "5519578e64416d7ca87c9d1f",
  "region": "us-en",
  "safeSearch": "Moderate",
  "pagesFetched": 1,
  "organicResultsFound": 5,
  "paginationStoppedReason": "max_results_reached",
  "fetchedAt": "2026-08-24T08:53:05.942821+00:00",
  "resultId": "5e0daa044968945e105fff34198278e9",
  "page": 1,
  "pagePosition": 1,
  "position": 1,
  "title": "Official site",
  "url": "https://openai.com/",
  "domain": "openai.com",
  "displayUrl": "openai.com",
  "description": "OpenAI"
}
```

The item comes from a successful published Actor run. Search rankings and snippets change over time, so the fixture proves the output contract rather than a current ranking.

## Run DuckDuckGo Scraper without code

1. Open [DuckDuckGo Search Scraper on Apify](https://apify.com/datascraperes/duckduckgo-search-results-scraper?fpr=edudata).
2. In the **Input** tab, add one or more **Search queries**.
3. Choose the result limit, page limit, regional market and Safe Search setting.
4. Click **Start**.
5. Open **Dataset** to inspect and export the organic results.

Use [`data/sample-input.json`](data/sample-input.json) for a five-result test and [`docs/no-code-guide.md`](docs/no-code-guide.md) for the complete web-interface walkthrough.

## Try DuckDuckGo Scraper with Apify's free plan

Apify's Free plan currently includes **$5 in monthly prepaid usage** and does not require a credit card. Available credit can cover a small first test, but it is not unlimited free usage.

Unused credit expires at the end of the billing cycle. Check the [current Apify pricing](https://apify.com/pricing?fpr=edudata) before running a larger batch.

## Quick start for developers

### Python

#### 1. Install the client

```bash
pip install -r examples/python/requirements.txt
```

#### 2. Set your Apify token

Linux/macOS:

```bash
export APIFY_API_TOKEN="your-token"
```

Windows PowerShell:

```powershell
$env:APIFY_API_TOKEN = "your-token"
```

#### 3. Run the example

```bash
python examples/python/scrape_duckduckgo.py
```

The script reads [`data/sample-input.json`](data/sample-input.json), runs the hosted Actor and prints each organic-result Dataset item as JSON.

## Input example

```json
{
  "queries": [
    "OpenAI"
  ],
  "maxResultsPerQuery": 5,
  "maxPagesPerQuery": 1,
  "region": "us-en",
  "safeSearch": "Moderate"
}
```

See [`docs/input-reference.md`](docs/input-reference.md) for defaults, accepted ranges, query normalization, markets and Safe Search values.

## Request examples

### cURL

[`examples/curl-request.md`](examples/curl-request.md) uses the synchronous Dataset endpoint and the checked-in sample input.

### Python

[`examples/python/scrape_duckduckgo.py`](examples/python/scrape_duckduckgo.py) runs the sample input. [`examples/python/batch_duckduckgo.py`](examples/python/batch_duckduckgo.py) demonstrates several queries, and [`examples/python/export_duckduckgo_csv.py`](examples/python/export_duckduckgo_csv.py) converts Dataset JSON to CSV.

### JavaScript

[`examples/javascript/request.mjs`](examples/javascript/request.mjs) uses the official Apify JavaScript client.

All examples call the hosted Actor. They do not contain a token, private endpoint, proxy configuration or scraping implementation.

## Output fields

| Field | Meaning |
| --- | --- |
| `type`, `resultId` | Item type and stable query-specific result identifier. |
| `query`, `queryId` | Original query and stable identifier derived from its normalized settings. |
| `region`, `safeSearch` | Regional market and filtering mode used for the query. |
| `page`, `pagePosition`, `position` | Source page, position on that page and organic position across fetched pages. |
| `title`, `url`, `domain` | Organic title, decoded destination and extracted hostname. |
| `displayUrl`, `description` | Displayed URL and visible result snippet when available. |
| `pagesFetched`, `organicResultsFound` | Query-level pagination and unique-result counts. |
| `paginationStoppedReason` | Reason pagination ended for the query. |
| `fetchedAt` | UTC timestamp recorded when the query completed. |

The default Key-Value Store also contains free `SUMMARY` and `QUERY_STATUSES` diagnostic records. See [`docs/output-reference.md`](docs/output-reference.md).

## Common use cases

Read [`docs/use-cases.md`](docs/use-cases.md) for complete workflows covering:

- DuckDuckGo keyword rank tracking by region.
- Competitor and domain visibility analysis.
- Batch keyword research and CSV export.
- Cross-engine SERP comparison.
- Scheduled ranking snapshots.

## How to scrape DuckDuckGo search results with Python

Use [`examples/python/scrape_duckduckgo.py`](examples/python/scrape_duckduckgo.py) for a complete hosted integration. It loads JSON input, calls the Actor and iterates over the default Dataset without reproducing the scraping infrastructure locally.

For multiple terms, use [`examples/python/batch_duckduckgo.py`](examples/python/batch_duckduckgo.py). Each query uses the same region, Safe Search and page settings in one run.

## DuckDuckGo SERP API JSON example

Each delivered result is an independent JSON object with ranking, destination and query context. `position` is global across fetched pages, while `pagePosition` is the position within one DuckDuckGo result page.

Inspect [`data/sample-output.json`](data/sample-output.json) for a complete item, including pagination metadata and the genuine collection timestamp.

## Export DuckDuckGo results to CSV

Run `python examples/python/export_duckduckgo_csv.py`. It reads the real sample JSON by default and writes `data/exported-duckduckgo-results.csv` with a stable 18-column order.

You can also export the hosted Apify Dataset directly as CSV, Excel, JSON or JSONL.

## FAQ

See [`docs/faq.md`](docs/faq.md) for answers about no-code usage, Python integration, pagination, regions, Safe Search, missing results, billing and exports.

## Limits and pricing

- Between **1 and 1,000 queries** per run, up to 500 characters each.
- Between **1 and 100 unique organic results** per query.
- Between **1 and 10 result pages** per query.
- **68 regional markets** plus Strict, Moderate or Off Safe Search.
- Current public price: **$0.60 per 1,000 organic results delivered**.

One successfully delivered Dataset item triggers one `organic-result` event at `$0.0006`. Empty queries, duplicate inputs, failed requests, status records and run summaries do not trigger that event. Apify platform usage can still apply according to the account plan. Verify the current contract on the [Actor page](https://apify.com/datascraperes/duckduckgo-search-results-scraper?fpr=edudata) before production use.

## Hosted version

Use the hosted Actor for batching, regions, pagination, schedules, API access, webhooks and managed Dataset storage:

[Run DuckDuckGo Search Scraper on Apify](https://apify.com/datascraperes/duckduckgo-search-results-scraper?fpr=edudata)

## Responsible use

DuckDuckGo controls result availability and ordering, so rankings, titles and snippets can vary by time and market. The Actor covers organic web results, not image, news, video or advertisement search.

Use returned data lawfully and respect the terms, access rules, privacy obligations and copyright that apply to your use case. Never commit an Apify token or other credentials to this repository.

## Support

For a problem with these examples, [open a GitHub issue](https://github.com/datacrawler-edu/scraping-duckduck-go/issues) with sanitized input and the error message. For an Actor execution problem, include the Apify run ID but never include your token.

## License

This repository is released under the MIT License.
