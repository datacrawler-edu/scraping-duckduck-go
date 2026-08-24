# Scraping DuckDuckGo without code

The hosted Actor can be run from Apify's web interface. This is the simplest option when you want DuckDuckGo organic results as a downloadable Dataset without installing a package.

## Step-by-step

1. Open [DuckDuckGo Search Scraper on Apify](https://apify.com/datascraperes/duckduckgo-search-results-scraper?fpr=edudata).
2. Open the **Input** tab.
3. Add one or more values to **Search queries**.
4. Choose **Maximum results per query** and **Maximum pages per query**.
5. Select a **Results region** and **Safe Search** mode.
6. Click **Start**.
7. Open **Dataset** when the run finishes, then export JSON, CSV, Excel or JSONL.

## First test

Use [`data/sample-input.json`](../data/sample-input.json). It requests five results from one page for one query. Search results change over time, so compare the returned field structure with the fixture rather than expecting the same ranking.

## Use Apify's monthly free usage credit

Apify's Free plan currently includes **$5 in monthly prepaid usage** and does not require a credit card. Use one query, one page and a small result limit first. The credit is not unlimited, and unused usage expires at the end of the billing cycle.

See the [current Apify pricing](https://apify.com/pricing?fpr=edudata) for current terms.

## What to check in the output

Each Dataset item represents one organic result. Inspect `query`, `region`, `page`, `position`, `title`, `url`, `domain` and `description`. The Key-Value Store contains `SUMMARY` and `QUERY_STATUSES` records for run-level diagnostics.

## Larger runs and pricing

A run accepts up to 1,000 queries, 100 results per query and 10 pages per query. The current price is $0.60 per 1,000 delivered organic results. Check the [Actor page](https://apify.com/datascraperes/duckduckgo-search-results-scraper?fpr=edudata) before production use because pricing and limits can change.
