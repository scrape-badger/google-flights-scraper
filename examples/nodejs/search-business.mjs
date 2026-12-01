// Search business class flights with the ScrapeBadger Google Flights Scraper API.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/search-business.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/google/google-flights/flights-search

const params = new URLSearchParams({
  departure_id: 'LHR',
  arrival_id: 'DXB',
  outbound_date: new Date(Date.now() + 60 * 864e5).toISOString().slice(0, 10),
  trip_type: 'one_way',
  travel_class: 'business',
  currency: 'GBP',
  gl: 'gb',
});

const response = await fetch(`https://scrapebadger.com/v1/google/flights/search?${params}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
