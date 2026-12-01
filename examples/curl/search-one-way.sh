#!/usr/bin/env bash
# Search one-way nonstop flights with the ScrapeBadger Google Flights Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/search-one-way.sh
# Docs: https://docs.scrapebadger.com/api-reference/google/google-flights/flights-search

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/google/flights/search" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'departure_id=SFO' \
  --data-urlencode 'arrival_id=NRT' \
  --data-urlencode "outbound_date=$(date -u -d '+30 days' +%F 2>/dev/null || date -u -v+30d +%F)" \
  --data-urlencode 'trip_type=one_way' \
  --data-urlencode 'stops=nonstop'
