"""Search round-trip flights with the ScrapeBadger Google Flights Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/search.py
Docs: https://docs.scrapebadger.com/api-reference/google/google-flights/flights-search
"""

import json
import os
from datetime import date, timedelta

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

response = requests.get(
    "https://scrapebadger.com/v1/google/flights/search",
    headers={"X-API-Key": API_KEY},
    params={
        "departure_id": "JFK",
        "arrival_id": "LHR",
        "outbound_date": (date.today() + timedelta(days=45)).isoformat(),
        "return_date": (date.today() + timedelta(days=52)).isoformat(),
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
