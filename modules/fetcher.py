"""
Author: Rosie Domenech
Module: fetcher.py
Description: Fetches historical NYS lottery winning numbers from NY Open Data API.
"""

import requests

BASE_URL = "https://data.ny.gov/resource/{dataset}.json"


def fetch_history(dataset_id: str, limit: int = 500) -> list:
    """
    Fetch historical winning numbers from NY Open Data.
    Returns a list of draw records.
    """
    url = BASE_URL.format(dataset=dataset_id)
    try:
        response = requests.get(
            url,
            params={"$limit": limit, "$order": "draw_date DESC"},
            timeout=15
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error fetching data: {e}")
        return []
