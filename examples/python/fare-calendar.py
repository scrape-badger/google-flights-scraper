"""Get the cheapest fare per date with the ScrapeBadger Google Flights Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/fare-calendar.py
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
        "departure_id": "JFK",
        "arrival_id": "LAX",
        "outbound_date_from": (date.today() + timedelta(days=14)).isoformat(),
        "outbound_date_to": (date.today() + timedelta(days=74)).isoformat(),
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
