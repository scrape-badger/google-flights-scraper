// Search round-trip flights with the ScrapeBadger Google Flights Scraper API.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/search.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/google/google-flights/flights-search

const params = new URLSearchParams({
  departure_id: 'JFK',
  arrival_id: 'LHR',
  outbound_date: new Date(Date.now() + 45 * 864e5).toISOString().slice(0, 10),
  return_date: new Date(Date.now() + 52 * 864e5).toISOString().slice(0, 10),
});

const response = await fetch(`https://scrapebadger.com/v1/google/flights/search?${params}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
