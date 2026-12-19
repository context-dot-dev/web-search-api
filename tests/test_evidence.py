"""Offline contract tests for the search and quote examples."""

import io
import json
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
import check_quote
import search

URL = "https://example.org/release"
RESULTS = {"results": [{"url": URL, "published_at": None}]}


class SearchTest(unittest.TestCase):
    @patch.dict(os.environ, {"CONTEXT_DEV_API_KEY": ""})
    @patch("search.urlopen")
    def test_keyless_search(self, send):
        send.return_value = io.BytesIO(json.dumps(RESULTS).encode())
        self.assertEqual(search.search("release", "example.org"), RESULTS)
        request = send.call_args.args[0]
        self.assertFalse(request.has_header("Authorization"))
        self.assertEqual(request.full_url, "https://api.context.dev/v1/search")
        self.assertEqual(json.loads(request.data), {
            "query": "release", "limit": 5,
            "index": {"id": "web", "includeDomains": ["example.org"]},
        })

    @patch.dict(os.environ, {"CONTEXT_DEV_API_KEY": "test"})
    @patch("search.urlopen")
    def test_authenticated_search_without_domain(self, send):
        send.return_value = io.BytesIO(b'{"results":[]}')
        self.assertEqual(search.search("release")["results"], [])
        request = send.call_args.args[0]
        self.assertEqual(request.get_header("Authorization"), "Bearer test")
        self.assertEqual(json.loads(request.data)["index"], {"id": "web"})


@patch("check_quote.post")
class QuoteTest(unittest.TestCase):
    def test_keeps_redirect_and_surrounding_context(self, fetch):
        fetch.return_value = {
            "url": URL + "/",
            "markdown": {"success": True, "data": "Preview only.\nRelease  4 is planned."},
        }
        evidence = check_quote.check_quote(RESULTS, URL, "Release 4")
        self.assertEqual(evidence["status"], "passage_found")
        self.assertIn("planned", evidence["context"])
        self.assertIsNone(evidence["published_at"])
        self.assertEqual(evidence["final_url"], URL + "/")

    def test_rejects_invented_url_and_empty_quote_before_fetch(self, fetch):
        for url, quote in [(URL + "/invented", "v4"), (URL, " ")]:
            with self.assertRaises(ValueError):
                check_quote.check_quote(RESULTS, url, quote)
        fetch.assert_not_called()

    def test_missing_quote(self, fetch):
        fetch.return_value = {"url": URL, "markdown": {"success": True, "data": "Release 4"}}
        result = check_quote.check_quote(RESULTS, URL, "Release 5")
        self.assertEqual(result["status"], "needs_review")
        self.assertIsNone(result["context"])

    def test_failed_format(self, fetch):
        fetch.return_value = {"url": URL, "markdown": {"success": False, "message": "timeout"}}
        with self.assertRaisesRegex(RuntimeError, "timeout"):
            check_quote.check_quote(RESULTS, URL, "v4")
