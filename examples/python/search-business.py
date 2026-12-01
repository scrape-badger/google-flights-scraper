"""Search business class flights with the ScrapeBadger Google Flights Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/search-business.py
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
        "departure_id": "LHR",
        "arrival_id": "DXB",
        "outbound_date": (date.today() + timedelta(days=60)).isoformat(),
        "trip_type": "one_way",
        "travel_class": "business",
        "currency": "GBP",
        "gl": "gb",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
