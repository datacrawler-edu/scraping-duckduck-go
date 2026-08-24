# Use cases

## DuckDuckGo keyword rank tracking

Run the same queries with a fixed `region`, `safeSearch`, `maxPagesPerQuery` and `maxResultsPerQuery`. Retain each Dataset and compare `position`, `url`, `title` and `description` between runs.

Rankings are time-dependent observations. Use `fetchedAt` and keep every input setting unchanged when comparing periods.

## Competitor and domain visibility research

Send commercial or informational keywords in `queries`. Group results by `domain` and compare how often each site appears and at which `position`.

Use separate runs for different regional markets so localization remains clear.

## Batch keyword research

Put several terms in the same `queries` array. Use [`examples/python/batch_duckduckgo.py`](../examples/python/batch_duckduckgo.py) as a starting point.

Inspect titles and descriptions to identify recurring topics and ranking domains. The Actor returns organic web results rather than advertising or vertical search modules.

## Cross-engine SERP comparison

Run equivalent query lists through DuckDuckGo and separate Google, Bing or Yahoo Actors. Normalize destination hostnames, then compare presence and position by engine.

Do not assume equivalent region codes produce identical localization. Preserve each engine's complete input with its Dataset.

## CSV export and scheduled snapshots

Download CSV directly from the Apify Dataset or run [`examples/python/export_duckduckgo_csv.py`](../examples/python/export_duckduckgo_csv.py). For recurring monitoring, attach the same Actor input to an Apify schedule and store every resulting Dataset separately.
