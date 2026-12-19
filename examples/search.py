"""Search the web and write ranked sources to stdout. Requires Python 3.9+."""

import argparse
import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def post(path, payload):
    headers = {"Content-Type": "application/json"}
    key = os.getenv("CONTEXT_DEV_API_KEY")
    if key:
        headers["Authorization"] = f"Bearer {key}"

    request = Request("https://api.context.dev/v1/" + path,
                      data=json.dumps(payload).encode(), headers=headers)
    try:
        with urlopen(request, timeout=60) as response:
            return json.load(response)
    except HTTPError as error:
        raise RuntimeError(f"HTTP {error.code}: {error.read().decode(errors='replace')}") from error
    except (URLError, TimeoutError) as error:
        raise RuntimeError(str(error)) from error


def search(query, domain=None):
    index = {"id": "web"}
    if domain:
        index["includeDomains"] = [domain]
    return post("search", {"query": query, "index": index, "limit": 5})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query")
    parser.add_argument("domain", nargs="?", help="Optional domain, e.g. python.org")
    args = parser.parse_args()
    try:
        print(json.dumps(search(args.query, args.domain), indent=2, ensure_ascii=False))
    except (RuntimeError, ValueError) as error:
        sys.exit(str(error))
