#!/usr/bin/env bash
# Search round-trip flights with the ScrapeBadger Google Flights Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/search.sh
# Docs: https://docs.scrapebadger.com/api-reference/google/google-flights/flights-search

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/google/flights/search" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'departure_id=JFK' \
  --data-urlencode 'arrival_id=LHR' \
  --data-urlencode "outbound_date=$(date -u -d '+45 days' +%F 2>/dev/null || date -u -v+45d +%F)" \
  --data-urlencode "return_date=$(date -u -d '+52 days' +%F 2>/dev/null || date -u -v+52d +%F)"
