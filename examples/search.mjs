// Node.js 18+. Redirect stdout to results.json to check a quote with check_quote.py.
const [query, domain] = process.argv.slice(2);
if (!query?.trim()) {
  console.error('Usage: node examples/search.mjs "query" [domain]');
  process.exit(1);
}

const index = { id: "web" };
if (domain) index.includeDomains = [domain];
const headers = { "Content-Type": "application/json" };
const key = process.env.CONTEXT_DEV_API_KEY;
if (key) headers.Authorization = `Bearer ${key}`;

try {
  const response = await fetch("https://api.context.dev/v1/search", {
    method: "POST",
    headers,
    body: JSON.stringify({ query, index, limit: 5 }),
    signal: AbortSignal.timeout(60_000),
  });
  if (!response.ok) throw new Error(`HTTP ${response.status}: ${await response.text()}`);
  console.log(JSON.stringify(await response.json(), null, 2));
} catch (error) {
  console.error(error.message);
  process.exitCode = 1;
}
