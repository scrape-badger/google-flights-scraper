"""Get the cheapest round-trip fare per date with the ScrapeBadger Google Flights Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/fare-calendar-round-trip.py
"""

import json
import os
from datetime import date, timedelta

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

response = requests.get(
    "https://scrapebadger.com/v1/google/flights/calendar",
    headers={"X-API-Key": API_KEY},
    params={
        "departure_id": "BOS",
        "arrival_id": "MIA",
        "outbound_date_from": (date.today() + timedelta(days=20)).isoformat(),
        "outbound_date_to": (date.today() + timedelta(days=50)).isoformat(),
        "trip_type": "round_trip",
        "trip_length_days": 5,
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
