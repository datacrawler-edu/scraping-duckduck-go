"""Run several DuckDuckGo queries in one hosted Actor call."""

from __future__ import annotations

import json

from scrape_duckduckgo import INPUT_PATH, scrape_duckduckgo


def main() -> None:
    run_input = json.loads(INPUT_PATH.read_text(encoding="utf-8"))
    run_input["queries"] = [
        "privacy search engine",
        "python web scraping",
        "open source search",
    ]
    run_input["maxResultsPerQuery"] = 10

    for item in scrape_duckduckgo(run_input):
        print(json.dumps(item, ensure_ascii=False))


if __name__ == "__main__":
    main()
