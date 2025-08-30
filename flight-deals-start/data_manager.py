import os
import logging
from typing import Any, Dict, List
import requests
from requests import Response, RequestException
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger("flight_deals")


class DataManager:
    """Handles interactions with Sheety API (prices + users)."""

    def __init__(self) -> None:
        self._token = os.environ["SHEETY_TOKEN"]
        self.prices_endpoint: str = os.environ["SHEETY_PRICES_ENDPOINT"]
        self.users_endpoint: str = os.environ["SHEETY_USERS_ENDPOINT"]
        self.destination_data: List[Dict[str, Any]] = []
        self.customer_data: List[Dict[str, Any]] = []


        self._headers = {
            "Authorization": f"Bearer {self._token}"
        }

    def get_destination_data(self) -> List[Dict[str, Any]]:
        """Fetch all destination data from Sheety (prices tab)."""
        try:
            response: Response = requests.get(
                url=self.prices_endpoint,
                headers=self._headers,
                timeout=15
            )
            response.raise_for_status()
            data = response.json()
            self.destination_data = data.get("prices", [])
            return self.destination_data
        except RequestException as exc:
            logger.error(f"❌ Failed to fetch destination data: {exc}")
            return []

    def update_destination_codes(self) -> None:
        """Update IATA codes in Sheety using PUT per row id."""
        for city in self.destination_data:
            new_data = {"price": {"iataCode": city["iataCode"]}}
            try:
                response: Response = requests.put(
                    url=f"{self.prices_endpoint}/{city['id']}",
                    json=new_data,
                    headers=self._headers,
                    timeout=15,
                )
                response.raise_for_status()
                logger.debug(f"✅ Updated city {city['city']} (id={city['id']})")
            except RequestException as exc:
                logger.warning(f"⚠️ Failed to update city {city.get('city')}: {exc}")

    def get_customer_emails(self) -> List[Dict[str, Any]]:
        """Fetch all user emails from Sheety (users tab)."""
        try:
            response: Response = requests.get(
                url=self.users_endpoint,
                headers=self._headers,
                timeout=15
            )
            response.raise_for_status()
            data = response.json()
            self.customer_data = data.get("users", [])
            return self.customer_data
        except RequestException as exc:
            logger.error(f"❌ Failed to fetch customer emails: {exc}")
            return []