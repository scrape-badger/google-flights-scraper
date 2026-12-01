#!/usr/bin/env bash
# Get the cheapest round-trip fare per date with the ScrapeBadger Google Flights Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/fare-calendar-round-trip.sh

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/google/flights/calendar" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'departure_id=BOS' \
  --data-urlencode 'arrival_id=MIA' \
  --data-urlencode "outbound_date_from=$(date -u -d '+20 days' +%F 2>/dev/null || date -u -v+20d +%F)" \
  --data-urlencode "outbound_date_to=$(date -u -d '+50 days' +%F 2>/dev/null || date -u -v+50d +%F)" \
  --data-urlencode 'trip_type=round_trip' \
  --data-urlencode 'trip_length_days=5'
