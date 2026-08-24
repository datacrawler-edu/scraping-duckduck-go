# FAQ

## Can I scrape DuckDuckGo without Python or code?

Yes. Open the [hosted Actor on Apify](https://apify.com/datascraperes/duckduckgo-search-results-scraper?fpr=edudata), add queries in the **Input** tab, click **Start** and inspect or export results from **Dataset**. See the [no-code guide](no-code-guide.md).

## Can I test it with Apify's free plan?

Apify's Free plan currently includes **$5 in monthly prepaid usage** and does not require a credit card. It can cover a small test while credit is available, but it is not unlimited free usage. Unused credit expires at the end of the billing cycle. Check the [current Apify pricing](https://apify.com/pricing?fpr=edudata).

## How do I scrape DuckDuckGo with Python?

Install the dependency in `examples/python/requirements.txt`, set `APIFY_API_TOKEN` and run [`examples/python/scrape_duckduckgo.py`](../examples/python/scrape_duckduckgo.py). It sends the checked-in JSON input to the hosted Actor and prints Dataset items.

## Can I send multiple queries in one request?

Yes. Add up to 1,000 values to `queries`. Blank and duplicate entries are removed automatically, and all normalized queries use the same result, page, region and Safe Search settings.

## Are positions global across pages?

`position` represents the organic ranking across all fetched pages for a query. `pagePosition` is the position within the individual page identified by `page`.

## Which DuckDuckGo regions are supported?

The Input selector provides 68 regional markets, including no-specific-region, country-language and broader language-market options. Use a separate run for each region you want to compare.

## Why did I receive fewer results than requested?

Configured values are maximums. DuckDuckGo may expose fewer unique results, pagination may end, duplicates can be removed or a persistent restriction can stop a query. Inspect `paginationStoppedReason`, `SUMMARY` and `QUERY_STATUSES`.

## Does the output include advertisements or image results?

No. Dataset items represent organic web results, not advertisements, image, news or video search results.

## How do I export DuckDuckGo results to CSV?

Run `python examples/python/export_duckduckgo_csv.py`. It reads `data/sample-output.json` and writes `data/exported-duckduckgo-results.csv` by default. Apify can also export the Dataset directly as CSV.

## How are results billed?

The current public price is $0.60 per 1,000 delivered organic results. Each Dataset item triggers one `organic-result` event. Empty queries, duplicates, failed requests, status records and run summaries do not trigger that event. Verify current pricing on the [Actor page](https://apify.com/datascraperes/duckduckgo-search-results-scraper?fpr=edudata).
