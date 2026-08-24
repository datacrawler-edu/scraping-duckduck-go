# Input reference

The hosted Actor accepts one required field and four optional search settings.

| Field | Type | Required | Default | Accepted values | Description |
| --- | --- | :---: | --- | --- | --- |
| `queries` | `string[]` | Yes | — | 1–1,000 non-empty items, up to 500 characters each | DuckDuckGo search queries. Duplicate and blank values are removed. |
| `maxResultsPerQuery` | `integer` | No | `10` | 1–100 | Maximum number of unique organic results delivered for each query. |
| `maxPagesPerQuery` | `integer` | No | `1` | 1–10 | Maximum number of result pages followed for each query. |
| `region` | `string` | No | `wt-wt` | One of 68 regional market codes | Localizes DuckDuckGo results; `wt-wt` requests no specific region. |
| `safeSearch` | `string` | No | `Moderate` | `Strict`, `Moderate`, `Off` | Controls filtering of explicit search results. |

## Query normalization

Blank values are ignored and repeated identical queries are processed once. A run uses the same region, page limit, result limit and Safe Search setting for every normalized query.

## Results and pages

`maxResultsPerQuery` and `maxPagesPerQuery` are maxima, not guaranteed counts. A query stops when it reaches the result limit, reaches the page limit, has no next page, exposes no more unique results or encounters a persistent source restriction.

Start with one page and a small result limit. Increase both only when the source exposes additional useful pages.

## Regions

Choose a region from the Apify Input selector. Examples include `us-en` for United States English, `es-es` for Spain, `uk-en` for the United Kingdom and `wt-wt` for no specific region.

Use separate runs when comparing regions so each Dataset has one unambiguous localization configuration.
