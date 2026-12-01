"""Search one-way nonstop flights with the ScrapeBadger Google Flights Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/search-one-way.py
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
        "departure_id": "SFO",
        "arrival_id": "NRT",
        "outbound_date": (date.today() + timedelta(days=30)).isoformat(),
        "trip_type": "one_way",
        "stops": "nonstop",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
