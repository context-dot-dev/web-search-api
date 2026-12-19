"""Check whether a quote occurs in a returned page. This does not judge the claim."""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from search import post


def normalize(text):
    return " ".join(text.split())


def check_quote(search_response, source_url, quote):
    quote = normalize(quote)
    if not quote:
        raise ValueError("Supply a nonempty quote.")

    result = next((r for r in search_response["results"] if r["url"] == source_url), None)
    if result is None:
        raise ValueError("URL missing from results. Choose an exact URL from this search.")

    page = post("web/scrape", {"url": source_url, "formats": {"markdown": True}})
    output = page["markdown"]
    if not output["success"]:
        raise RuntimeError(output.get("message") or "Markdown unavailable.")

    text = normalize(output["data"])
    start = text.find(quote)
    matched = start >= 0
    return {
        "status": "passage_found" if matched else "needs_review",
        "url": source_url,
        "final_url": page["url"],
        "published_at": result.get("published_at"),
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "quote": quote,
        "context": text[max(0, start - 160):start + len(quote) + 160] if matched else None,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path, help="JSON from search.py or search.mjs")
    parser.add_argument("url")
    parser.add_argument("quote")
    args = parser.parse_args()
    try:
        response = json.loads(args.results.read_text(encoding="utf-8"))
        evidence = check_quote(response, args.url, args.quote)
    except (OSError, ValueError, RuntimeError, KeyError, TypeError) as error:
        sys.exit(f"Could not check source: {error}")
    print(json.dumps(evidence, indent=2, ensure_ascii=False))
    if evidence["status"] == "needs_review":
        sys.exit(2)
