// Get the cheapest round-trip fare per date with the ScrapeBadger Google Flights Scraper API.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/fare-calendar-round-trip.mjs  (Node.js 18+)

const params = new URLSearchParams({
  departure_id: 'BOS',
  arrival_id: 'MIA',
  outbound_date_from: new Date(Date.now() + 20 * 864e5).toISOString().slice(0, 10),
  outbound_date_to: new Date(Date.now() + 50 * 864e5).toISOString().slice(0, 10),
  trip_type: 'round_trip',
  trip_length_days: '5',
});

const response = await fetch(`https://scrapebadger.com/v1/google/flights/calendar?${params}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
