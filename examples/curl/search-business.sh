#!/usr/bin/env bash
# Search business class flights with the ScrapeBadger Google Flights Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/search-business.sh
# Docs: https://docs.scrapebadger.com/api-reference/google/google-flights/flights-search

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/google/flights/search" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'departure_id=LHR' \
  --data-urlencode 'arrival_id=DXB' \
  --data-urlencode "outbound_date=$(date -u -d '+60 days' +%F 2>/dev/null || date -u -v+60d +%F)" \
  --data-urlencode 'trip_type=one_way' \
  --data-urlencode 'travel_class=business' \
  --data-urlencode 'currency=GBP' \
  --data-urlencode 'gl=gb'
