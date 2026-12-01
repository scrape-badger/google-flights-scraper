#!/usr/bin/env bash
# Get the cheapest fare per date with the ScrapeBadger Google Flights Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/fare-calendar.sh

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/google/flights/calendar" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'departure_id=JFK' \
  --data-urlencode 'arrival_id=LAX' \
  --data-urlencode "outbound_date_from=$(date -u -d '+14 days' +%F 2>/dev/null || date -u -v+14d +%F)" \
  --data-urlencode "outbound_date_to=$(date -u -d '+74 days' +%F 2>/dev/null || date -u -v+74d +%F)"
