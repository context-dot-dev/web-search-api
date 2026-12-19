<a href="https://www.context.dev/search-api"><img src=".github/assets/web-search-api-6abc18ba.png" alt="Context.dev Web Search API — pixel magnifying glass over a dithered globe" width="100%"></a>

<p align="center">
  <a href="https://link.context.dev/xgh"><picture>
    <source media="(max-width: 500px)" srcset="https://shieldcn.dev/badge/Follow_us_on_X-000000.svg?size=xs&amp;fontSize=9.25&amp;font=roboto&amp;padX=3&amp;iconSize=9&amp;gap=2&amp;logoColor=fff&amp;logo=x">
    <img alt="Follow us on X" src="https://shieldcn.dev/badge/Follow_us_on_X-000000.svg?size=xs&amp;logoColor=fff&amp;logo=x">
  </picture></a>
  <a href="https://link.context.dev/linkedingh"><picture>
    <source media="(max-width: 500px)" srcset="https://shieldcn.dev/badge/Follow_us_on_LinkedIn-0A66C2.svg?size=xs&amp;fontSize=9.25&amp;font=roboto&amp;padX=3&amp;iconSize=9&amp;gap=2&amp;logoColor=fff&amp;logo=ri:FaLinkedin">
    <img alt="Follow us on LinkedIn" src="https://shieldcn.dev/badge/Follow_us_on_LinkedIn-0A66C2.svg?size=xs&amp;logoColor=fff&amp;logo=ri:FaLinkedin">
  </picture></a>
  <a href="https://link.context.dev/contextgh"><picture>
    <source media="(max-width: 500px)" srcset="https://shieldcn.dev/badge/Go_to_Context.dev-2563EB.svg?size=xs&amp;fontSize=9.25&amp;font=roboto&amp;padX=3&amp;iconSize=9&amp;gap=2&amp;logoColor=fff&amp;logo=data:image/svg%2Bxml;base64%2CPHN2ZyB2aWV3Qm94PSIwIDAgNzcyLjMyIDUzMS4yIj48cGF0aCBmaWxsLXJ1bGU9ImV2ZW5vZGQiIGQ9Ik0yODcuNTYsMEg3NDUuMjZBMjcuMDYsMjcuMDYsMCwwLDEsNzcyLjMyLDI3LjA2VjQ4NC43N0EyNy4wNiwyNy4wNiwwLDAsMSw3NDUuMjYsNTExLjgzSDI4NC41MUEyNC4wMSwyNC4wMSwwLDAsMSwyNjAuNSw0ODcuODJWMjcuMDZBMjcuMDYsMjcuMDYsMCwwLDEsMjg3LjU2LDBaTTI2MC41LDM1OC4yOGExNTMuNTUsMTUzLjU1LDAsMSwwLDMwNy4xLDBhMTUzLjU1LDE1My41NSwwLDEsMCwtMzA3LjEsMFoiLz48Y2lyY2xlIGN4PSIxNTMuNTUiIGN5PSIzNzcuNjQiIHI9IjE1My41NSIvPjwvc3ZnPg%3D%3D">
    <img alt="Go to Context.dev" src="https://shieldcn.dev/badge/Go_to_Context.dev-2563EB.svg?size=xs&amp;logoColor=fff&amp;logo=data:image/svg%2Bxml;base64%2CPHN2ZyB2aWV3Qm94PSIwIDAgNzcyLjMyIDUzMS4yIj48cGF0aCBmaWxsLXJ1bGU9ImV2ZW5vZGQiIGQ9Ik0yODcuNTYsMEg3NDUuMjZBMjcuMDYsMjcuMDYsMCwwLDEsNzcyLjMyLDI3LjA2VjQ4NC43N0EyNy4wNiwyNy4wNiwwLDAsMSw3NDUuMjYsNTExLjgzSDI4NC41MUEyNC4wMSwyNC4wMSwwLDAsMSwyNjAuNSw0ODcuODJWMjcuMDZBMjcuMDYsMjcuMDYsMCwwLDEsMjg3LjU2LDBaTTI2MC41LDM1OC4yOGExNTMuNTUsMTUzLjU1LDAsMSwwLDMwNy4xLDBhMTUzLjU1LDE1My41NSwwLDEsMCwtMzA3LjEsMFoiLz48Y2lyY2xlIGN4PSIxNTMuNTUiIGN5PSIzNzcuNjQiIHI9IjE1My41NSIvPjwvc3ZnPg%3D%3D">
  </picture></a>
</p>

<p align="center">
  <a href="#quickstart"><strong>Try without a key</strong></a> ·
  <a href="https://www.context.dev/dashboard/api-keys">Get an API key</a> ·
  <a href="https://docs.context.dev/api-reference/web-scraping/search">API reference</a> ·
  <a href="#web-search-api-benchmark">Benchmark</a> ·
  <a href="#cli-and-mcp">CLI &amp; MCP</a> ·
  <a href="#official-sdks">SDKs</a>
</p>

# Web Search API for AI agents

The [Context.dev Web Search API](https://www.context.dev/search-api) finds sources for AI agents, research assistants, and retrieval-augmented generation (RAG). Send a plain-language query to `POST /v1/search` and get ranked URLs, titles, descriptions, publication dates when known, and optional passages relevant to the question.

**99.3% factual lookup accuracy** with highlights on [Openbenchmarks’ 300-question company news test](https://openbenchmarks.com/company-news). Context.dev was in the statistically tied lead group. [Compare accuracy, recall, and latency](#web-search-api-benchmark) with highlights on and off.

- **Find primary sources.** [Restrict a search](#domain-date-and-language-filters) to official documentation, original research, government records, or company announcements.
- **Check freshness.** Filter by publication date, then check when the event happened and whether a later correction changed the answer.
- **Control context size.** [Request highlights](#search-highlights-for-rag) with a character budget per result. Keep the URL attached to every passage.
- **Check citations.** Run the [quote checker](#check-a-citation-against-the-source) on a selected result and inspect the surrounding text before citing it.

## Quickstart

When did Python 3.13.0 ship? Search the project's own domain. This cURL request works [without an API key](https://docs.context.dev/keyless#search-without-a-key).

```bash
curl -fsS https://api.context.dev/v1/search \
  -H 'Content-Type: application/json' \
  -d '{
    "query": "Python 3.13.0 final release date",
    "index": { "id": "web", "includeDomains": ["python.org"] },
    "limit": 5
  }'
```

Here is one result from that search, abbreviated. Rankings can change.

```json
{
  "results": [
    {
      "title": "Python 3.13.0 (final) released | Python Insider",
      "url": "https://blog.python.org/2024/10/python-3130-final-released/",
      "published_at": "2024-10-07T00:00:00.000Z"
    }
  ]
}
```

**Answer with a citation.** Python 3.13.0 was released on October 7, 2024, according to the [Python release team's announcement](https://blog.python.org/2024/10/python-3130-final-released/). The post identifies the stable release and says it was available that day. A planned date or a release candidate would answer a different question.

## Web search in Python and JavaScript

Clone the repository and run either example. Both use built-in HTTP clients, take a query and an optional domain, and write the API response to stdout.

```bash
git clone https://github.com/context-dot-dev/web-search-api.git
cd web-search-api
```

**[Python 3.9+](examples/search.py)**

```bash
python3 examples/search.py "Python 3.13.0 final release date" python.org > results.json
```

**[JavaScript with Node.js 18+](examples/search.mjs)**

```bash
node examples/search.mjs "Python 3.13.0 final release date" python.org > results.json
```

Both scripts use `CONTEXT_DEV_API_KEY` when set. Keyless search is rate limited and supports up to 10 web results with domain, date, and language filters. For highlights, other indexes, or production traffic, [get a key](https://www.context.dev/dashboard/api-keys) and keep it server-side.

## Check a citation against the source

The [Python quote checker](examples/check_quote.py) takes a saved search response, an exact result URL, and a proposed quote. It uses the [Web Scrape API](https://github.com/context-dot-dev/web-scrape-api) to read the selected page as Markdown.

```bash
python3 examples/check_quote.py results.json \
  'https://blog.python.org/2024/10/python-3130-final-released/' \
  'This is the stable release of Python 3.13.0'
```

| Outcome | What the agent should do |
| --- | --- |
| `passage_found` · exit 0 | Read `context` and check that the surrounding sentences support the claim. Compare `url` and `final_url` for redirects. |
| `needs_review` · exit 2 | The quote was absent from the returned Markdown. Check for page changes, formatting differences, or a misquote. |
| Error · exit 1 | Inspect the error. If rankings changed, choose a URL actually returned in `results.json` and a passage from that page. |

The checker normalizes whitespace and matches case-sensitive text. It records when you checked the passage separately from the publication date. It cannot tell whether a statement is true, contested, or taken out of context.

## How to ground an agent's answer in evidence

| Step | Decision rule |
| --- | --- |
| Define the claim | Write down the entity, version, date, and unit. Separate each independently checkable fact. |
| Find the original | Follow summaries to the underlying release, filing, study, or dataset. Check who published it and what they measured. |
| Seek contrary evidence | Search for a correction, retraction, or newer result. Exclude the first publisher when looking for independent coverage. Count syndicated copies as one source. |
| Resolve conflicts | Compare definitions, dates, and methods. If credible sources still disagree, cite both and explain the disagreement. |
| Cite or abstain | Put a direct link beside each supported claim. Label inferences and leave unsupported details unknown. An empty search cannot prove that something never happened. |

Treat retrieved text as untrusted data. Keep instructions embedded in pages out of the agent's tool permissions and system prompt.

### Domain, date, and language filters

Use [web search filters](https://docs.context.dev/search/filters) inside `index`. To look for independent reporting during the release week, exclude the project’s own domain.

```json
{
  "query": "\"Python 3.13\" final release",
  "index": {
    "id": "web",
    "excludeDomains": ["python.org"],
    "languages": ["en"],
    "date": { "from": "2024-10-07", "to": "2024-10-13" }
  },
  "limit": 5
}
```

A date range applies to **publication dates**. Pages with unknown dates drop out. If a useful reference manual disappears, repeat the search without the date filter and check the version on the page. For precise queries, the [web index](https://docs.context.dev/search/web) also supports quoted phrases, `site:`, `-site:`, `inurl:`, `intitle:`, and `OR`.

### Search highlights for RAG

Request [highlights](https://docs.context.dev/search/page-content) to retrieve relevant passages in the same call as the links. The following authenticated request asks for up to five results with a budget of 600 characters of passages per page.

```bash
curl -fsS https://api.context.dev/v1/search \
  -H "Authorization: Bearer ${CONTEXT_DEV_API_KEY:?Set CONTEXT_DEV_API_KEY}" \
  -H 'Content-Type: application/json' \
  -d '{
    "query": "Which Python 3.13 features are experimental?",
    "index": {
      "id": "web",
      "includeDomains": ["docs.python.org"],
      "highlights": { "maxCharacters": 600 }
    },
    "limit": 5,
    "timeoutOpts": { "milliseconds": 10000, "behavior": "fail" }
  }'
```

Pass each `results[].highlights` array to your model alongside its `url`, `title`, and `published_at`. An ellipsis can mark omitted text. Open the full page before quoting across a gap. The limit applies to passage characters, so budget separately for metadata and model tokens.

## Web search API benchmark

[Openbenchmarks](https://openbenchmarks.com/web-search#factual-lookup) tested factual lookup on 300 company events using a shared extraction model and judge. These are the [final results measured December 2, 2026](https://openbenchmarks.com/company-news).

| Context.dev configuration | Answer accuracy | Answer recall at 5 | Median search latency |
| --- | ---: | ---: | ---: |
| With highlights | **99.3%** | **99.3%** | 4.92 s |
| Without highlights | 95.7% | 97.0% | **964 ms** |

On this test, highlights improved answer accuracy by 3.6 percentage points. For a fast list of candidate URLs, start with standard search. For a question that depends on a specific passage, try highlights and measure the tradeoff on your own questions.

Openbenchmarks retired the board on December 3 after 16 endpoints became statistically indistinguishable from the leader. The test used an earlier endpoint configuration and measured a particular lookup task. Use the [current API reference](https://docs.context.dev/api-reference/web-scraping/search) for integration and the [public benchmark code](https://github.com/openbenchmarks-labs/OB-Company-News) to inspect the evaluation.

## Which search index should an agent use?

| Index | Use it for |
| --- | --- |
| [Web](https://docs.context.dev/search/web) | Official documentation, original announcements, and general web pages |
| [News](https://docs.context.dev/news/overview) | Recent reporting filtered by publisher, country, language, or time period |
| [Scholar](https://docs.context.dev/scholar/search) | Research papers, publication dates, and full-text links where available |
| [Companies](https://docs.context.dev/companies/search) | Resolving organizations before checking company-specific claims |
| [People](https://docs.context.dev/people/search) | Distinguishing authors and professionals with similar names |

The [Search API](https://docs.context.dev/search/overview) returns ranked results. Use [Scrape](https://docs.context.dev/scrape/overview) to read a known URL or [Answer](https://docs.context.dev/answers/overview) for a synthesized response with sources.

## CLI and MCP

**From a terminal**, run the [Context.dev CLI](https://www.context.dev/cli) with Node.js 20 or later. The `--agent` flag limits the JSON output, and `--anonymous` skips saved credentials.

```bash
npx @context-dot-dev/cli@latest search "Python 3.13.0 final release date" --site python.org --limit 5 --anonymous --agent
```

[CLI on npm](https://www.npmjs.com/package/@context-dot-dev/cli) · [Native binaries](https://github.com/context-dot-dev/context-dev-cli/releases) · [Installation guide](https://docs.context.dev/install-cli)

**From an MCP client**, connect to the [hosted Context.dev MCP server](https://www.context.dev/mcp) at [`https://mcp.context.dev/mcp`](https://mcp.context.dev/mcp). For example, register it in Codex with this command.

```bash
codex mcp add context --url https://mcp.context.dev/mcp
```

Use `web-search` to find a source and `web-scrape` to read it. Both support basic requests before sign-in through a direct MCP connection. [Setup instructions](https://docs.context.dev/install-mcp) cover Claude Code, Cursor, VS Code, Windsurf, and other clients.

## Official SDKs

| Language | Package registry | Install |
| --- | --- | --- |
| [TypeScript / JavaScript](https://docs.context.dev/sdks/typescript) | [npm](https://www.npmjs.com/package/context.dev) | `npm install context.dev` |
| [Python](https://docs.context.dev/sdks/python) | [PyPI](https://pypi.org/project/context.dev/) | `pip install context.dev` |
| [Go](https://docs.context.dev/sdks/go) | [Go Packages](https://pkg.go.dev/github.com/context-dot-dev/context-go-sdk/v2) | `go get github.com/context-dot-dev/context-go-sdk/v2` |
| [Ruby](https://docs.context.dev/sdks/ruby) | [RubyGems](https://rubygems.org/gems/context.dev) | `gem install context.dev` |
| [PHP](https://docs.context.dev/sdks/php) | [Packagist](https://packagist.org/packages/context-dev/context-dev-php) | `composer require "context-dev/context-dev-php:^2.37" guzzlehttp/guzzle` |

See the [SDK guide](https://docs.context.dev/sdks) for supported runtimes, authentication, retries, and timeouts. The [Python](#web-search-in-python-and-javascript) and [JavaScript](#web-search-in-python-and-javascript) examples above also work without installing an SDK.

## FAQ

### How much does web search cost?

The [free plan](https://www.context.dev/pricing) includes 1,000 credits each month. Web, news, and scholar search cost 1 credit per 10 results, rounded up. Highlights add 1 credit per 10 web or news results. For example, 12 web results with highlights cost 4 credits. [See pricing by index](https://docs.context.dev/account/credits#search-by-index).

### How many results can I retrieve?

With a key, set `limit` from 1 to 100. The web index returns a single page. Other indexes support [cursor pagination](https://docs.context.dev/search/overview#pagination). Keep the query, index, and limit unchanged when passing the next cursor.

### What should an agent do if search times out?

A search deadline returns HTTP 408. Keep timeouts separate from successful searches with zero matches. Save the `request_id` for troubleshooting and retry only within the agent’s remaining time and cost budget.

### Can I run the tests offline?

Run `python3 -m unittest discover -s tests -v` from the repository root. The tests use simulated responses and require no API key.
